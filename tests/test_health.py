from fastapi.testclient import TestClient
from app.api import app

client = TestClient(app)


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

  # These backend tests help catch regressions as you develop the service.  