"""PengBanana

Has a PenguinBanana. Particularly tasty.
"""
from dataclasses import dataclass
from typing import Literal

from ... import penglang as pl

@dataclass
class PenguinBanana:
    """
    *PengLang* has a thing known as bananas.
    They are nutritious for the average penguin.
    Penguins eat them because they are "cool".
    
    Args:
        name (str): Clearly, penguins need to check their banana names.
        size (float | int): Used to check the BMI.
        weight (float | int): Stronger the better! Mainly for fighting other bananas. They are also used to prevent sweesh swashing.
        freshness (int): Make sure they aren't rotten.
        potassium (float): What's the point of eating a banana if there isn't any potassium?
        species (str): The type of banana. These are very different from names. Beware!
        peeled (bool): Whether the banana has been peeled or not
        eaten (bool): Whether the banana has been eaten or not
    """
    name: str
    size: float
    weight: float
    freshness: int
    potassium: float
    species: str
    peeled: bool = False
    eaten: bool = False
    def peel(self, log: bool = False) -> Literal["Can't peel an eaten banana."] | None:
        """
        Peel the banana. Will not work if the banana has already been eaten.
        Args:
            log: Whether to log the result or not. Defaults to False.

        Returns:
            Literal["Can't peel an eaten banana."] | None: Result of whether the banana has been peeled or not.
        """
        if self.eaten:
            pl.say("the banana is already eaten!") if log else None
            return "Can't peel an eaten banana."
        self.peeled = True

    def eat(self, log: bool = True) -> Literal["unpeeled"] | None:
        """
        Eat the banana. Will not work if the banana hasn't been peeled.
        Args:
            log: Whether to log the result or not. Defaults to False.

        Returns:
            Literal["unpeeled"] | None: Result of whether the banana has been eaten or not.
        """
        if not self.peeled:
            pl.say("it is not peeled!") if log else None
            return "unpeeled"

        self.eaten = True

    def throw(self, log: bool = True) -> Literal["eat it"] | None:
        """
        Throw the banana. Does nothing. Will not work if the banana hasn't been eaten.
        Args:
            log: Whether to log the result or not. Defaults to False.

        Returns:
            Literal["eat it"] | None: Result of whether the banana has been thrown or not.
        """
        if not self.eaten:
            pl.say("the banana is not eaten!")
            return "eat it"

    def get_potassium(self):
        """
        Check how potassiumized the banana is.
        Returns:
            float | int: amount of potassium.
        """
        return self.potassium

    def potassium_to_freshness_ratio(self):
        """
        Check the positivity of the banana.

        Formula:
            ``Potassium / Freshness``

        Returns:
            float | int: the potassium to freshness ratio.
        """
        return self.potassium / self.freshness

    def bmi(self):
        """
        Get the BMI. Formula: ``weight / size**2``
        
        Returns:
            float | int: the BMI of the banana.
        """
        return self.weight / (self.size**2)

    def get_weight_category(self) -> Literal["tiny banana", "normal banana", "big banana", "chonky banana"]:
        """
        get weight category: Some penguins go on a diet. Lighter the more diet-friendly!

        - 0-1: tiny banana

        - 1-3: normal banana

        - 3-5: big banana

        - >5: chonky banana
        
        Returns:
            Literal["tiny banana", "normal banana", "big banana", "chonky banana"]: the result of the above
        """
        bmi = self.bmi()
        if bmi <= 1:
            return "tiny banana"
        elif bmi <= 3:
            return "normal banana"
        elif bmi <= 5:
            return "big banana"
        else:
            return "chonky banana"

    def quality_ratio(self) -> float | int:
        """
        How rich the banana is. Used to check the best bananas.
        Formula:
            ``(Potassium * Freshness) / (BMI * 50)``

        Returns:
            float | int: quality ratio
        """
        return (self.potassium * self.freshness) / (self.bmi() * 50)

        

        