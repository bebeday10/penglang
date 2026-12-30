from dataclasses import dataclass


@dataclass
class PenguinSpiderLegPart:
    blood_amount: float | int = 0

    def push_blood(self):
        self.blood_amount += 1

        return self.blood_amount