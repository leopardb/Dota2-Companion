from flask import Flask, request

from .game_state import format_clock, parse_game_state
from .state_tracker import StateTracker


def create_app() -> Flask:
    app = Flask(__name__)
    tracker = StateTracker()

    @app.post("/")
    def receive_game_state() -> tuple[str, int]:
        payload = request.get_json()
        state = parse_game_state(payload)

        if state is not None and tracker.update(state):
            clock = format_clock(state.clock_time)
            print(f"{clock} | {state.game_state} | paused={state.paused}")

        return "", 200

    return app


def run() -> None:
    app = create_app()
    app.run(host="127.0.0.1", port=3000, threaded=False)
