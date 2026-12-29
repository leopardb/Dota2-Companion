from pathlib import Path

from pygame import mixer

from .events import GameEvent


class AudioPlayer:
    def __init__(self, audio_dir: Path) -> None:
        mixer.init()

        self._sounds = {
            "stack": mixer.Sound(audio_dir / "stack.wav"),
        }

    def play(self, event: GameEvent) -> None:
        sound = self._sounds.get(event.name)

        if sound is not None:
            sound.play()

    def close(self) -> None:
        mixer.quit()
