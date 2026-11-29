from dataclasses import dataclass
from math import ceil
import string


@dataclass
class PenguinMouthOpeningMachine:
    word: str
    def count_mouth_openings(self):
        return ceil(len([opening for opening in self.word if not opening in list("aeiouAEIOU" + string.punctuation) and not opening.isspace()]) / 2)