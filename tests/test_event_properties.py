from hypothesis import given
from hypothesis import strategies as st

from dota2_companion.events import (
    GAME_IN_PROGRESS,
    EventEngine,
    GameEvent,
)
from dota2_companion.game_state import GameState


@given(
    previous=st.integers(min_value=0, max_value=7200),
    delta=st.integers(min_value=0, max_value=180),
)
def test_event_detection_property(
    previous: int,
    delta: int,
) -> None:
    current = previous + delta

    engine = EventEngine()
    engine.update(GameState(previous, GAME_IN_PROGRESS, False))

    result = engine.update(GameState(current, GAME_IN_PROGRESS, False))

    candidates = [
        t
        for t in range(45, current + 1, 60)
        if previous < t <= current and current - t <= 5
    ]

    expected = GameEvent("stack", candidates[-1]) if candidates else None

    assert result == expected


@given(
    minute=st.integers(min_value=0, max_value=120),
    delay=st.integers(min_value=0, max_value=5),
)
def test_event_uniqueness_property(
    minute: int,
    delay: int,
) -> None:
    engine = EventEngine()

    threshold = 45 + minute * 60
    current = threshold + delay

    engine.update(GameState(threshold - 1, GAME_IN_PROGRESS, False))

    assert engine.update(GameState(current, GAME_IN_PROGRESS, False)) == GameEvent(
        "stack", threshold
    )

    for clock in [current, threshold - 1, current, current + 1]:
        assert engine.update(GameState(clock, GAME_IN_PROGRESS, False)) is None
