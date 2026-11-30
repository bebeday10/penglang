from dataclasses import dataclass
from rich import print

@dataclass
class PenguinSayAction:
    default_speech: str = ""
    separator: str = ""
    surrounding: str = ""
    upper: bool = False
    def exec(self, speech: str | None = None, *extra):
        speech = self.separator.join([speech, *extra]) or self.default_speech
        speech = speech.upper() if self.upper else speech
        print(f"{self.surrounding}{speech}{self.surrounding}")