from flask import Flask, request
from pprint import pprint

app = Flask(__name__)


@app.post("/")
def receive_game_state():

    data = request.get_json()
    pprint(data)

    return "", 200


def run() -> None:
    app.run(host="127.0.0.1", port=3000)
