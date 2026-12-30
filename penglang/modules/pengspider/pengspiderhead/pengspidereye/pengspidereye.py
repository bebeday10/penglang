from dataclasses import dataclass

from .pengspidereyebrow import PenguinSpiderEyebrow
from .pengspiderpupil import PenguinSpiderPupil

@dataclass
class PenguinSpiderEye:
    pupil: PenguinSpiderPupil | None = None
    eyebrow: PenguinSpiderEyebrow | None = None
    blinks: int = 0
    open: bool = True

    def __post_init__(self):
        self.pupil = self.pupil or PenguinSpiderPupil()
        self.eyebrow = self.eyebrow or PenguinSpiderEyebrow()
        
    def toggle(self) -> bool:
        self.open = not self.open
        return self.open

    def blink(self) -> int:
        self.blinks += 1
        return self.blinks