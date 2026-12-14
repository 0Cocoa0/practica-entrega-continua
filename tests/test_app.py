from app import app


def test_hola_mundo_status_code():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_hola_mundo_content():
    client = app.test_client()
    response = client.get("/")
    html = response.get_data(as_text=True)
    assert "¡Hola Mundo!" in html
    assert "text/html" in response.content_type
