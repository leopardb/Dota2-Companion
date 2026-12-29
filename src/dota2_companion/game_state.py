from dataclasses import dataclass


@dataclass(frozen=True)
class GameState:
    clock_time: int
    game_state: str
    paused: bool


def parse_game_state(payload: object) -> GameState | None:
    if not isinstance(payload, dict):
        return None

    map_data = payload.get("map")

    if not isinstance(map_data, dict):
        return None

    clock_time = map_data.get("clock_time")
    game_state = map_data.get("game_state")
    paused = map_data.get("paused")

    if (
        type(clock_time) is not int
        or not isinstance(game_state, str)
        or not isinstance(paused, bool)
    ):
        return None

    return GameState(
        clock_time=clock_time,
        game_state=game_state,
        paused=paused,
    )


def format_clock(seconds: int) -> str:
    sign = "-" if seconds < 0 else ""
    minutes, seconds = divmod(abs(seconds), 60)

    return f"{sign}{minutes:02d}:{seconds:02d}"
