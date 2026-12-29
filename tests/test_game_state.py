import pytest

from dota2_companion.game_state import (
    GameState,
    format_clock,
    parse_game_state,
)


@pytest.mark.parametrize(
    "seconds, expected",
    [
        (-68, "-01:08"),
        (-1, "-00:01"),
        (0, "00:00"),
        (59, "00:59"),
        (60, "01:00"),
        (345, "05:45"),
    ],
)
def test_format_clock(seconds: int, expected: str) -> None:
    assert format_clock(seconds) == expected


def test_parse_game_state() -> None:
    payload = {
        "map": {
            "clock_time": -68,
            "game_state": "DOTA_GAMERULES_STATE_PRE_GAME",
            "paused": False,
        }
    }

    expected = GameState(
        clock_time=-68,
        game_state="DOTA_GAMERULES_STATE_PRE_GAME",
        paused=False,
    )

    assert parse_game_state(payload) == expected


@pytest.mark.parametrize(
    "payload",
    [
        None,
        {},
        {"map": {}},
        {"map": None},
        {
            "map": {
                "clock_time": True,
                "game_state": "PRE_GAME",
                "paused": False,
            }
        },
    ],
)
def test_parse_invalid_game_state(payload: object) -> None:
    assert parse_game_state(payload) is None
