"""PengAntPlace

Has PenguinAntPlace, which ants and enemies can be at.
"""
from dataclasses import dataclass


@dataclass
class PenguinAntPlace:
    """
    Penguin ant place. Ants and enemies can be here. Only ants and enemies on the same location can fight.

    Args:
        name (str): Name of the place. Defaults to "Place".
    """
    name: str = "Place"