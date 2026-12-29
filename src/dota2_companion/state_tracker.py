from .game_state import GameState


class StateTracker:
    def __init__(self) -> None:
        self._previous: GameState | None = None

    def update(self, state: GameState) -> bool:
        if state == self._previous:
            return False

        self._previous = state
        return True
