from collections.abc import Callable
from pathlib import Path

from flask import Flask, request

from .audio import AudioPlayer
from .events import EventEngine, GameEvent
from .game_state import format_clock, parse_game_state
from .state_tracker import StateTracker


def create_app(
    on_event: Callable[[GameEvent], None] | None = None,
) -> Flask:
    app = Flask(__name__)
    tracker = StateTracker()
    engine = EventEngine()

    @app.post("/")
    def receive_game_state() -> tuple[str, int]:
        payload = request.get_json()
        state = parse_game_state(payload)

        if state is None:
            return "", 200

        if tracker.update(state):
            clock = format_clock(state.clock_time)
            print(f"{clock} | {state.game_state} | paused={state.paused}")

        event = engine.update(state)

        if event is not None:
            print(f"Event: {event.name} | {format_clock(event.clock_time)}")

            if on_event is not None:
                on_event(event)

        return "", 200

    return app


def run() -> None:
    player = AudioPlayer(Path("assets/audio"))

    try:
        app = create_app(on_event=player.play)
        app.run(host="127.0.0.1", port=3000, threaded=False)
    finally:
        player.close()
