"""Pruebas unitarias de la API: comprueban la traducción de errores a HTTP."""

from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import (
    NotificadorEspia,
    RelojFijo,
    RepositorioEnMemoria,
)
from tests.unit.test_casos_de_uso import AHORA, LUNES_10


def _cliente():
    deps = Dependencias(
        RepositorioEnMemoria(),
        NotificadorEspia(),
        RelojFijo(AHORA),
    )
    return TestClient(crear_app(deps)), deps


def _solicitud(**cambios):
    base = {
        "paciente": "Paciente Uno",
        "telefono": "600111222",
        "especialidad": "dermatologia",
        "inicio": LUNES_10,
    }
    return {**base, **cambios}


def test_cancelar_inexistente_devuelve_404():
    cliente, _ = _cliente()

    respuesta = cliente.delete("/citas/999")

    assert respuesta.status_code == 404


def test_fecha_no_valida_devuelve_422():
    cliente, deps = _cliente()

    respuesta = cliente.post(
        "/citas",
        json=_solicitud(inicio="no es una fecha"),
    )

    assert respuesta.status_code == 422
    assert deps.notificador.enviados == []


def test_sin_disponibilidad_devuelve_409():
    cliente, _ = _cliente()

    for i in range(10):
        respuesta = cliente.post(
            "/citas",
            json=_solicitud(telefono=f"6001110{i:02d}"),
        )

        if respuesta.status_code == 409:
            return

    raise AssertionError("Nunca se agotó la disponibilidad")
