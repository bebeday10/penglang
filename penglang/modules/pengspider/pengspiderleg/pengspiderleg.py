from dataclasses import dataclass
from .pengspiderlegpart import PenguinSpiderLegPart
from .pengspiderjoint import PenguinSpiderJoint

@dataclass
class PenguinSpiderLeg:
    joint: PenguinSpiderJoint | None = None
    lower: PenguinSpiderLegPart | None = None
    upper: PenguinSpiderLegPart | None = None
    def __post_init__(self):
        self.lower = self.lower or PenguinSpiderLegPart()
        self.upper = self.upper or PenguinSpiderLegPart()
        self.joint = self.joint or PenguinSpiderJoint()

    def push_blood(self):
        return [self.lower.push_blood(), self.upper.push_blood()]