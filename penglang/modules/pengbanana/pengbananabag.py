"""PengBananaBag
Has ``PenguinBananaBag``, which holds ``PenguinBanana``s.
"""
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import pengbanana as pb

@dataclass
class PenguinBananaBag:
    """
    Penguins use banana bags to carry bananas.  
    This was because carrying bananas were "too hard".
    
    The bananas in the bag can be reversed. Not *inversed*!

    Args:
        bananas (list["pb.PenguinBanana"] | None): List of bananas in the bag. Optional.
    """
    bananas: list["pb.PenguinBanana"] | None = None
    def __post_init__(self):
        if self.bananas == None:
            self.bananas = []

    def add_banana(self, banana: "pb.PenguinBanana"):
        """
        Add a banana to the bag.
        Args:
            banana ("pb.PenguinBanana"): The banana to be added.

        Returns:
            None: in-place
        """
        self.bananas.append(banana)

    def remove_banana(self, banana: int):
        """
        Remove a banana by index.
        Args:
            banana (int): The index of the banana to be removed.

        Returns:
            None: in-place
        """
        self.bananas.pop(banana)

    def count(self):
        """
        Get the amount of bananas in the bag.
        
        Returns:
            int: the amount of bananas
        """
        return len(self.bananas)

    def has_banana(self, banana: "pb.PenguinBanana"):
        """
        Check whether a banana is in the bag.
        Args:
            banana: The banana to be checked.

        Returns:
            bool: Whether the banana is in the bag.
        """
        return banana in self.bananas

    def get_bananas(self) -> list["pb.PenguinBanana"] | None:
        """
        Get the actual list of the banana bag.
        
        Returns:
            list["pb.PenguinBanana"] | None: the actual list of bananas.
        """
        return self.bananas

    def reverse_bananas(self):
        """
        The bananas in the bag can be reversed. Not *inversed*!
        Returns:
            None: in-place
        """
        self.bananas = self.bananas[::-1]

    def get_banana(self, banana: int = 0) -> "pb.PenguinBanana | None":
        """
        Get a banana by index. Returns None when the index is higher than the length of the bag.
        Args:
            banana (int): The index for the banana.

        Returns:
            "pb.PenguinBanana | None": The actual banana.
        """
        try:
            return self.bananas[banana]
        except IndexError:
            return None
        
    def __getitem__(self, item):
        return self.bananas[item]
    
    def __contains__(self, item):
        return self.has_banana(item)