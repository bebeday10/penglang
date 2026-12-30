from dataclasses import dataclass

from .pengspiderfang import PenguinSpiderFang


@dataclass
class PenguinSpiderMouth:
    fangs: list[PenguinSpiderFang] | None = None

    def __post_init__(self):
        self.fangs = self.fangs or [PenguinSpiderFang() for _ in range(2)]

    def bite(self):
        return [fang.bite() for fang in self.fangs]

    def harvest(self):
        return sum([fang.harvest() for fang in self.fangs])

    def get_venom(self):
        return sum([fang.get_venom() for fang in self.fangs])
