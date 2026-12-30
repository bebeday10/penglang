from dataclasses import dataclass

from .pengspiderhead import PenguinSpiderHead
from .pengspiderleg import PenguinSpiderLegGroup

@dataclass
class PenguinSpider:
    name: str = "Spider"
    leg_groups: list[PenguinSpiderLegGroup] | None = None
    head: PenguinSpiderHead | None = None
    blood: int = 0

    def __post_init__(self):
        self.leg_groups = self.leg_groups or [
            PenguinSpiderLegGroup("left"),
            PenguinSpiderLegGroup("right")
        ]
        self.head = self.head or PenguinSpiderHead()
        
    def blink(self):
        return self.head.blink()
    
    def push_blood(self):
        blood_cost = len([leg for leg_group in self.leg_groups for leg in leg_group.legs]) * 2
        self.blood -= blood_cost
        return [leg_group.push_blood() for leg_group in self.leg_groups]
    
    def bite(self):
        return self.head.bite()

    def harvest(self):
        result = self.head.harvest()
        self.blood += result
        return result
    
    def get_venom(self):
        return self.head.get_venom()