from dataclasses import dataclass
from .pengspidereye import PenguinSpiderEye

@dataclass
class PenguinSpiderEyePair:
    left: PenguinSpiderEye | None = None
    right: PenguinSpiderEye | None = None

    def __post_init__(self):
        self.left = self.left or PenguinSpiderEye()
        self.right = self.right or PenguinSpiderEye()

    def blink(self):
        left = self.left.blink()
        right = self.right.blink()
        return [left, right]

    def toggle(self):
        self.left.toggle()
        self.right.toggle()