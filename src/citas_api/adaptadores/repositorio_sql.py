"""Adaptador del puerto RepositorioCitas con SQLAlchemy Core sobre PostgreSQL.

Toda consulta es un texto fijo con parámetros con nombre.
"""

from dataclasses import replace

from sqlalchemy import Engine, text

from citas_api.dominio.modelos import Cita, Profesional

PROFESIONALES = [
    ("Dra. Lucía Ferrer", "cardiologia"),
    ("Dr. Andrés Molina", "cardiologia"),
    ("Dra. Carmen Ibáñez", "cardiologia"),
    ("Dr. Pablo Santos", "dermatologia"),
    ("Dra. Elena Vidal", "dermatologia"),
    ("Dr. Javier Ortega", "medicina_general"),
    ("Dra. Nuria Campos", "medicina_general"),
    ("Dr. Sergio Prieto", "medicina_general"),
]


def _a_cita(f) -> Cita:
    profesional = Profesional(f.profesional_id, f.nombre, f.especialidad)
    return Cita(
        f.id,
        profesional,
        f.paciente,
        f.telefono,
        f.especialidad,
        f.inicio,
        f.fin,
        f.estado,
    )


class RepositorioCitasSQL:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    def crear_esquema(self) -> None:
        with self.engine.begin() as conn:
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS profesionales ("
                    " id SERIAL PRIMARY KEY, nombre TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL)"
                )
            )
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS citas ("
                    " id SERIAL PRIMARY KEY,"
                    " profesional_id INTEGER NOT NULL REFERENCES profesionales(id),"
                    " paciente TEXT NOT NULL, telefono TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL, inicio TIMESTAMP NOT NULL,"
                    " fin TIMESTAMP NOT NULL, estado TEXT NOT NULL DEFAULT 'activa')"
                )
            )
            n = conn.execute(text("SELECT count(*) FROM profesionales")).scalar()
            if n == 0:
                for nombre, esp in PROFESIONALES:
                    conn.execute(
                        text("INSERT INTO profesionales (nombre, especialidad) VALUES (:n, :e)"),
                        {"n": nombre, "e": esp},
                    )

    def profesionales_de(self, especialidad: str) -> list[Profesional]:
        with self.engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT id, nombre, especialidad FROM profesionales"
                    " WHERE especialidad = :e ORDER BY id"
                ),
                {"e": especialidad},
            ).all()
        return [Profesional(f.id, f.nombre, f.especialidad) for f in filas]

    def citas_activas_de(self, profesional_id: int) -> list[Cita]:
        with self.engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT c.id, c.profesional_id, p.nombre, c.paciente, c.telefono,"
                    " c.especialidad, c.inicio, c.fin, c.estado"
                    " FROM citas c JOIN profesionales p ON p.id = c.profesional_id"
                    " WHERE c.profesional_id = :p AND c.estado = 'activa'"
                ),
                {"p": profesional_id},
            ).all()
        return [_a_cita(f) for f in filas]

    def guardar(self, cita: Cita) -> Cita:
        with self.engine.begin() as conn:
            nuevo_id = conn.execute(
                text(
                    "INSERT INTO citas (profesional_id, paciente, telefono,"
                    " especialidad, inicio, fin)"
                    " VALUES (:p, :pa, :t, :e, :i, :f) RETURNING id"
                ),
                {
                    "p": cita.profesional.id,
                    "pa": cita.paciente,
                    "t": cita.telefono,
                    "e": cita.especialidad,
                    "i": cita.inicio,
                    "f": cita.fin,
                },
            ).scalar()
        return replace(cita, id=nuevo_id)

    def obtener(self, cita_id: int) -> Cita | None:
        with self.engine.connect() as conn:
            fila = conn.execute(
                text(
                    "SELECT c.id, c.profesional_id, p.nombre, c.paciente, c.telefono,"
                    " c.especialidad, c.inicio, c.fin, c.estado"
                    " FROM citas c JOIN profesionales p ON p.id = c.profesional_id"
                    " WHERE c.id = :id"
                ),
                {"id": cita_id},
            ).first()
        return None if fila is None else _a_cita(fila)

    def actualizar(self, cita: Cita) -> None:
        with self.engine.begin() as conn:
            conn.execute(
                text("UPDATE citas SET estado = :e WHERE id = :id"),
                {"e": cita.estado, "id": cita.id},
            )

    def historial(self, telefono: str) -> list[Cita]:
        with self.engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT c.id, c.profesional_id, p.nombre, c.paciente, c.telefono,"
                    " c.especialidad, c.inicio, c.fin, c.estado"
                    " FROM citas c JOIN profesionales p ON p.id = c.profesional_id"
                    " WHERE c.telefono = :tel ORDER BY c.inicio"
                ),
                {"tel": telefono},
            ).all()
        return [_a_cita(f) for f in filas]
