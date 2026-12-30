from dataclasses import dataclass
from .pengspidereye import PenguinSpiderEyePair
from .pengspidermouth.pengspidermouth import PenguinSpiderMouth


@dataclass
class PenguinSpiderHead:
    eye_pairs: list[PenguinSpiderEyePair] | None = None
    mouth: PenguinSpiderMouth | None = None

    def __post_init__(self):
        self.eye_pairs = self.eye_pairs or [PenguinSpiderEyePair() for _ in range(4)]
        self.mouth = self.mouth or PenguinSpiderMouth()

    def blink(self) -> list[list[int]]:
        return [eye_pair.blink() for eye_pair in self.eye_pairs]

    def toggle_eyes(self):
        [eye_pair.toggle() for eye_pair in self.eye_pairs]
        
    def bite(self):
        return self.mouth.bite()
    
    def harvest(self):
        return self.mouth.harvest()
    
    def get_venom(self):
        return self.mouth.get_venom()