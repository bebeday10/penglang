"""PengUpCounter
Counter that only lets you count up.
"""
from dataclasses import dataclass
from typing import Any

from .pengcounter import PenguinCounter
from ..pengdecorator import penguin_attribute_prohibit

@dataclass
class PenguinUpCounter(PenguinCounter):
    """Counter that only lets you count up."""
    def count_down(self, interval: int | None = None):
        """
        Counting down is strictly prohibited.
        """
        raise PermissionError("Counting down prohibited.")

    @penguin_attribute_prohibit(["count"])
    def __getattribute__(self, name: str, /) -> Any:
        return super().__getattribute__(name)