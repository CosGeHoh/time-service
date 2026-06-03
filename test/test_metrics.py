from app import app

def test_metrics():

    client = app.test_client()

    client.get('/time')
    client.get('/time')

    response = client.get('/metrics')

    data = response.get_json()

    assert response.status_code == 200
    assert data["count"] >= 3
