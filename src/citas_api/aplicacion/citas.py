"""Casos de uso de las citas. Reciben sus dependencias por el constructor (inyección)."""

from citas_api.dominio.agenda import Franja, solapa
from citas_api.dominio.errores import CitaNoEncontrada, SinDisponibilidad
from citas_api.dominio.modelos import Cita, comprobar_cancelable, validar_solicitud
from citas_api.dominio.puertos import Notificador, Reloj, RepositorioCitas


class ReservarCita:
    def __init__(self, repo: RepositorioCitas, notificador: Notificador, reloj: Reloj) -> None:
        self.repo = repo
        self.notificador = notificador
        self.reloj = reloj

    def __call__(self, paciente: str, telefono: str, especialidad: str, inicio: str) -> Cita:
        ahora = self.reloj.ahora()
        tel, ini, fin = validar_solicitud(paciente, telefono, especialidad, inicio, ahora)
        for prof in self.repo.profesionales_de(especialidad):
            nueva = Franja(prof.id, ini, fin)
            ocupadas = [
                Franja(prof.id, c.inicio, c.fin) for c in self.repo.citas_activas_de(prof.id)
            ]
            if not any(solapa(nueva, f) for f in ocupadas):
                cita = self.repo.guardar(Cita(None, prof, paciente, tel, especialidad, ini, fin))
                self.notificador.enviar(
                    tel,
                    "Cita confirmada",
                    f"ReservaSalud: cita de {especialidad} el {ini:%d/%m/%Y}"
                    f" a las {ini:%H:%M} con {prof.nombre}. Ref. {cita.id}",
                )
                return cita
        raise SinDisponibilidad("No hay profesionales libres")


class CancelarCita:
    def __init__(self, repo: RepositorioCitas, notificador: Notificador, reloj: Reloj) -> None:
        self.repo = repo
        self.notificador = notificador
        self.reloj = reloj

    def __call__(self, cita_id: int) -> None:
        cita = self.repo.obtener(cita_id)
        if cita is None:
            raise CitaNoEncontrada("La cita no existe")
        comprobar_cancelable(cita, self.reloj.ahora())
        self.repo.actualizar(cita.cancelada())
        self.notificador.enviar(
            cita.telefono,
            "Cita cancelada",
            f"ReservaSalud: se ha cancelado su cita de {cita.especialidad}"
            f" del {cita.inicio:%d/%m/%Y} a las {cita.inicio:%H:%M}. Ref. {cita_id}",
        )


class ConsultarHistorial:
    def __init__(self, repo: RepositorioCitas) -> None:
        self.repo = repo

    def __call__(self, telefono: str) -> list[Cita]:
        return self.repo.historial(telefono.replace(" ", ""))
