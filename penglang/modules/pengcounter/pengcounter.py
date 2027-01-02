"""
# PengCounter
Counters are cool.  
Penguins are cool.
A simplistic counter for daily needs.
"""
from dataclasses import dataclass

@dataclass
class PenguinCounter:
    """
    A little counter for all your needs.
    """
    count: int
    interval: int
    def count_up(self, interval: int | None = None):
        """
        Count up interval from ``count``.
        Args:
            interval (int): The amount it goes up. When unsupplied, based on this object's set interval.

        Returns:
            None: in-place
        """
        interval = interval or self.interval
        self.count += interval

    def count_down(self, interval: int | None = None):
        """
        Count down interval from ``count``.
        Args:
            interval (int): The amount it goes down. When unsupplied, based on this object's set interval.

        Returns:
            None: in-place
        """
        interval = interval or self.interval
        self.count -= interval

    def __str__(self):
        return str(self.count)
