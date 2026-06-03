from app import app

def test_time_not_zero():

    client = app.test_client()

    response = client.get('/time')

    data = response.get_json()

    assert response.status_code == 200
    assert data["time"] != 0
