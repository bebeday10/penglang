"""
PengTitleCounter

Achieve the knowledge of knowing what you're actually counting.
"""
from . import PenguinCounter
from dataclasses import dataclass

@dataclass
class PenguinTitleCounter(PenguinCounter):
    """
    Achieve the knowledge of knowing what you're actually counting with a title counter.

    Args:
        title (str): the title of the counter.
    """
    title: str

    def change_title(self, new_title: str):
        """
        Changes the title to the new title.
        Args:
            new_title (str): the new title to overwrite.

        Returns:
            None: in-place
        """
        self.title = new_title

    def __str__(self):
        return f"{self.title}: {self.count}"