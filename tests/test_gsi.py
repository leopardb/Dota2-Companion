import pytest
from flask.testing import FlaskClient

from dota2_companion.gsi import create_app


@pytest.fixture
def client() -> FlaskClient:
    app = create_app()
    return app.test_client()


def test_get_not_allowed(client: FlaskClient) -> None:
    response = client.get("/")

    assert response.status_code == 405


def test_valid_payload(
    client: FlaskClient,
    capsys: pytest.CaptureFixture[str],
) -> None:
    payload = {
        "map": {
            "clock_time": 345,
            "game_state": "DOTA_GAMERULES_STATE_GAME_IN_PROGRESS",
            "paused": False,
        }
    }

    response = client.post("/", json=payload)

    assert response.status_code == 200
    assert response.data == b""

    captured = capsys.readouterr()

    assert "05:45" in captured.out


def test_incomplete_payload(
    client: FlaskClient,
    capsys: pytest.CaptureFixture[str],
) -> None:
    response = client.post("/", json={"map": {}})

    assert response.status_code == 200
    assert capsys.readouterr().out == ""


def test_malformed_json(client: FlaskClient) -> None:
    response = client.post(
        "/",
        data="{",
        content_type="application/json",
    )

    assert response.status_code == 400


def test_repeated_payload(
    client: FlaskClient,
    capsys: pytest.CaptureFixture[str],
) -> None:
    payload = {
        "map": {
            "clock_time": 345,
            "game_state": "DOTA_GAMERULES_STATE_GAME_IN_PROGRESS",
            "paused": False,
        }
    }

    client.post("/", json=payload)
    client.post("/", json=payload)

    captured = capsys.readouterr()

    assert captured.out.count("05:45") == 1
