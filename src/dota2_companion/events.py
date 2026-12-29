from dataclasses import dataclass

from .game_state import GameState

STACK_INTERVAL = 60
STACK_OFFSET = 45
STACK_MAX_DELAY = 5

GAME_IN_PROGRESS = "DOTA_GAMERULES_STATE_GAME_IN_PROGRESS"


@dataclass(frozen=True)
class GameEvent:
    name: str
    clock_time: int


class EventEngine:
    def __init__(self) -> None:
        self._previous_clock: int | None = None

    def update(self, state: GameState) -> GameEvent | None:
        if state.game_state != GAME_IN_PROGRESS:
            self._previous_clock = None
            return None

        if state.paused or state.clock_time < 0:
            return None

        current = state.clock_time
        previous = self._previous_clock

        if previous is None:
            self._previous_clock = current
            return None

        if current <= previous:
            return None

        self._previous_clock = current

        event_time = current - ((current - STACK_OFFSET) % STACK_INTERVAL)

        if (
            event_time >= STACK_OFFSET
            and previous < event_time <= current
            and current - event_time <= STACK_MAX_DELAY
        ):
            return GameEvent(
                name="stack",
                clock_time=event_time,
            )

        return None
