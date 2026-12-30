from dataclasses import dataclass


@dataclass
class PenguinSpiderFang:
    sharpness: float | int = 0.05
    venom: float | int = 0
    blood: float | int = 0

    def bite(self):
        self.blood += 1
        self.venom -= 1
        return [self.blood, self.venom]

    def harvest(self):
        temp = self.blood
        self.blood = 0
        return temp

    def get_venom(self):
        self.venom += 1

        return self.venom