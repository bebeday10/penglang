from dataclasses import dataclass
from typing import Any


@dataclass
class PenguinFarm:
    grows: Any
    def grow(self):
        return self.grows()