from tests.caracterizacion.conftest import dia_laborable, solicitud

TEL = "+34600111222"


def test_cancelar_devuelve_204_y_envia_sms(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)
    cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    r = cliente.delete("/citas/1")

    assert r.status_code == 204
    sms = buzon_sms.mensajes()[-1]
    assert sms["asunto"] == "Cita cancelada"
    assert sms["texto"] == (
        f"ReservaSalud: se ha cancelado su cita de dermatologia del {inicio:%d/%m/%Y} "
        f"a las {inicio:%H:%M}. Ref. 1"
    )


def test_cancelar_dos_veces_devuelve_409(cliente):
    cliente.post("/citas", json=solicitud())
    cliente.delete("/citas/1")

    assert cliente.delete("/citas/1").status_code == 409


def test_cancelar_cita_inexistente_devuelve_404(cliente):
    assert cliente.delete("/citas/9999").status_code == 404


def test_cita_cancelada_libera_el_hueco(cliente):
    inicio = dia_laborable(hora=12).isoformat()
    for i in range(2):
        cliente.post("/citas", json=solicitud(inicio=inicio, telefono=f"60011100{i}"))
    assert (
        cliente.post("/citas", json=solicitud(inicio=inicio, telefono="600111999")).status_code
        == 409
    )

    cliente.delete("/citas/1")
    r = cliente.post("/citas", json=solicitud(inicio=inicio, telefono="600111999"))

    assert r.status_code == 201
    assert r.json()["profesional"] == "Dr. Pablo Santos"


def test_historial_ordenado_por_fecha_con_estado(cliente):
    tarde = dia_laborable(dias_vista=10, hora=10)
    pronto = dia_laborable(dias_vista=5, hora=10)
    cliente.post("/citas", json=solicitud(inicio=tarde.isoformat()))
    cliente.post("/citas", json=solicitud(inicio=pronto.isoformat()))
    cliente.delete("/citas/1")

    r = cliente.get(f"/pacientes/{TEL}/citas")

    assert r.status_code == 200
    assert [(c["id"], c["estado"]) for c in r.json()] == [(2, "activa"), (1, "cancelada")]


def test_paciente_sin_citas_recibe_lista_vacia(cliente):
    r = cliente.get("/pacientes/600000000/citas")

    assert r.status_code == 200
    assert r.json() == []


def test_especialidades_con_su_duracion(cliente):
    r = cliente.get("/especialidades")

    assert r.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]
