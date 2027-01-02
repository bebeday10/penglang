"""
PengDownCounter

Counter that only lets you count down.
"""
from dataclasses import dataclass
from typing import Any

from .pengcounter import PenguinCounter
from ..pengdecorator import penguin_attribute_prohibit

@dataclass
class PenguinDownCounter(PenguinCounter):
    """
    Counter that only lets you count down.
    """
    def count_up(self, interval: int | None = None):
        """
        Counting up is strictly prohibited.
        """
        raise PermissionError("Counting up prohibited.")

    @penguin_attribute_prohibit(["count"])
    def __getattribute__(self, name: str, /) -> Any:
        return super().__getattribute__(name)