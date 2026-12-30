from dataclasses import dataclass
from .pengspiderleg import PenguinSpiderLeg

@dataclass
class PenguinSpiderLegGroup:
    name: str = "unnamed"
    legs: list[PenguinSpiderLeg] | None = None
    def __post_init__(self):
        self.legs = self.legs or [PenguinSpiderLeg() for _ in range(4)]

    def push_blood(self):
        return [leg.push_blood() for leg in self.legs]