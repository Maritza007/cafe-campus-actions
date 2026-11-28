from fastapi.testclient import TestClient

from app.main import BEBIDAS, app

client = TestClient(app)


def test_salud_responde_ok():
    response = client.get("/salud")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_bebidas_no_esta_vacia():
    response = client.get("/bebidas")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_bebidas_tienen_campos_y_precio_valido():
    # Regla de negocio: toda bebida debe tener datos completos y precio positivo.
    campos = {"id", "nombre", "categoria", "precio"}
    for bebida in BEBIDAS:
        assert campos.issubset(bebida.keys())
        assert bebida["precio"] > 0


def test_bebida_inexistente_devuelve_404():
    response = client.get("/bebidas/999")
    assert response.status_code == 404
