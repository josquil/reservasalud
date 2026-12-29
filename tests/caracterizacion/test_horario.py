from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    "hora, minuto, codigo, detalle",
    [
        (7, 45, 422, "Fuera del horario de consulta"),
        (8, 0, 201, None),
        (8, 15, 201, None),
        (19, 15, 201, None),
        (19, 30, 201, None),
        (19, 45, 422, "Fuera del horario de consulta"),
        (10, 7, 422, "Las citas empiezan cada 15 minutos"),
    ],
    ids=["0745", "0800", "0815", "1915", "1930", "1945", "1007"],
)
def test_limites_del_horario(cliente, hora, minuto, codigo, detalle):
    inicio = dia_laborable(dias_vista=5, hora=hora, minuto=minuto)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == codigo
    if detalle:
        assert r.json() == {"detail": detalle}


def test_fin_de_semana_se_rechaza(cliente):
    d = dia_laborable(dias_vista=14)
    sabado = d + timedelta(days=5 - d.weekday())

    r = cliente.post("/citas", json=solicitud(inicio=sabado.isoformat()))

    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}


def test_cardiologia_a_las_1930_se_acepta_y_termina_despues_del_cierre(cliente):
    inicio = dia_laborable(dias_vista=6, hora=19, minuto=30)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()
