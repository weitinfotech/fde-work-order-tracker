from fastapi.testclient import TestClient
from fastapi_blog.app.main import create_app


def test_life_span():

    app=create_app()

    with TestClient(app) as clinet:

        print(app.state)
        assert hasattr(app.state, "repository")

        response= clinet.get("/work-orders")

        assert response.status_code==200

        assert response.json()["total"]==0