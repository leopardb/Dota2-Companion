import pytest

from dota2_companion.events import (
    GAME_IN_PROGRESS,
    EventEngine,
    GameEvent,
)
from dota2_companion.game_state import GameState


@pytest.mark.parametrize(
    "previous, current, expected",
    [
        (43, 44, None),
        (44, 45, GameEvent("stack", 45)),
        (43, 47, GameEvent("stack", 45)),
        (45, 45, None),
        (44, 51, None),
        (104, 105, GameEvent("stack", 105)),
    ],
)
def test_stack_event(
    previous: int,
    current: int,
    expected: GameEvent | None,
) -> None:
    engine = EventEngine()

    engine.update(GameState(previous, GAME_IN_PROGRESS, False))
    result = engine.update(GameState(current, GAME_IN_PROGRESS, False))

    assert result == expected


def test_paused_game() -> None:
    engine = EventEngine()

    engine.update(GameState(44, GAME_IN_PROGRESS, False))

    assert engine.update(GameState(45, GAME_IN_PROGRESS, True)) is None

    assert engine.update(GameState(45, GAME_IN_PROGRESS, False)) == GameEvent(
        "stack", 45
    )


def test_no_duplicate_event() -> None:
    engine = EventEngine()

    engine.update(GameState(44, GAME_IN_PROGRESS, False))

    assert engine.update(GameState(45, GAME_IN_PROGRESS, False)) == GameEvent(
        "stack", 45
    )

    assert engine.update(GameState(45, GAME_IN_PROGRESS, False)) is None

    assert engine.update(GameState(46, GAME_IN_PROGRESS, False)) is None


def test_new_game_resets_engine() -> None:
    engine = EventEngine()

    for _ in range(2):
        engine.update(GameState(-30, "DOTA_GAMERULES_STATE_PRE_GAME", False))

        engine.update(GameState(44, GAME_IN_PROGRESS, False))

        assert engine.update(GameState(45, GAME_IN_PROGRESS, False)) == GameEvent(
            "stack", 45
        )
