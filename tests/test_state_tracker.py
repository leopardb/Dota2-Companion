import pytest

from dota2_companion.game_state import GameState
from dota2_companion.state_tracker import StateTracker


def test_duplicate_state() -> None:
    tracker = StateTracker()
    state = GameState(
        clock_time=40,
        game_state="IN_PROGRESS",
        paused=False,
    )

    assert tracker.update(state) is True
    assert tracker.update(state) is False


@pytest.mark.parametrize(
    "new_state",
    [
        GameState(41, "IN_PROGRESS", False),
        GameState(40, "IN_PROGRESS", True),
        GameState(40, "POST_GAME", False),
    ],
)
def test_state_changes(new_state: GameState) -> None:
    tracker = StateTracker()
    original_state = GameState(40, "IN_PROGRESS", False)

    tracker.update(original_state)

    assert tracker.update(new_state) is True
    assert tracker.update(new_state) is False
