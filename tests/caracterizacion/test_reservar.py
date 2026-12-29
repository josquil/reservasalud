import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud

DOMINIO = "@sms.reservasalud.test"


def test_cardiologia_dura_45_minutos_y_primera_profesional(cliente):
    inicio = dia_laborable(hora=9)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json() == {
        "id": 1,
        "profesional": "Dra. Lucía Ferrer",
        "especialidad": "cardiologia",
        "inicio": inicio.isoformat(),
        "fin": inicio.replace(minute=45).isoformat(),
    }


def test_si_la_hora_esta_ocupada_se_asigna_el_siguiente_profesional(cliente):
    inicio = dia_laborable(hora=9).isoformat()

    r1 = cliente.post(
        "/citas",
        json=solicitud(especialidad="medicina_general", inicio=inicio, telefono="600111222"),
    )
    r2 = cliente.post(
        "/citas",
        json=solicitud(especialidad="medicina_general", inicio=inicio, telefono="600111333"),
    )

    assert (r1.status_code, r1.json()["profesional"]) == (201, "Dr. Javier Ortega")
    assert (r2.status_code, r2.json()["profesional"]) == (201, "Dra. Nuria Campos")


def test_si_todos_estan_ocupados_devuelve_409(cliente):
    inicio = dia_laborable(hora=11).isoformat()
    respuestas = [
        cliente.post(
            "/citas",
            json=solicitud(especialidad="dermatologia", inicio=inicio, telefono=f"60011100{i}"),
        )
        for i in range(3)
    ]

    assert [r.status_code for r in respuestas] == [201, 201, 409]
    assert respuestas[2].json() == {"detail": "No hay profesionales libres"}


def test_telefono_con_espacios_se_normaliza(cliente, buzon_sms):
    r = cliente.post("/citas", json=solicitud(telefono="+34 600 111 222"))

    assert r.status_code == 201
    assert buzon_sms.mensajes()[0]["para"] == f"34600111222{DOMINIO}"


def test_texto_exacto_del_sms_de_confirmacion(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["asunto"] == "Cita confirmada"
    assert sms[0]["texto"] == (
        f"ReservaSalud: cita de dermatologia el {inicio:%d/%m/%Y} a las {inicio:%H:%M} "
        "con Dr. Pablo Santos. Ref. 1"
    )


@pytest.mark.parametrize(
    "cambios, detalle",
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "123"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "no-es-una-fecha"}, "Fecha no válida"),
        ({"inicio": "2020-01-06T10:00:00"}, "No se puede reservar en el pasado"),
    ],
    ids=[
        "especialidad",
        "paciente_vacio",
        "telefono_corto",
        "telefono_guiones",
        "fecha_ilegible",
        "fecha_pasada",
    ],
)
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))

    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_cardiologia_1000_y_1015_se_solapan_con_la_misma_profesional(cliente):
    # Comportamiento actual (probable defecto): solo detecta colisiones de inicio exacto.
    # Se fija tal cual; no se corrige en este laboratorio (ver Issue).
    inicio = dia_laborable(hora=10)
    r1 = cliente.post(
        "/citas",
        json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat(), telefono="600111222"),
    )
    r2 = cliente.post(
        "/citas",
        json=solicitud(
            especialidad="cardiologia",
            inicio=inicio.replace(minute=15).isoformat(),
            telefono="600111333",
        ),
    )

    assert (r1.status_code, r1.json()["profesional"]) == (201, "Dra. Lucía Ferrer")
    assert (r2.status_code, r2.json()["profesional"]) == (201, "Dra. Lucía Ferrer")
