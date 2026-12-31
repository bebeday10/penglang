from dataclasses import dataclass
from difflib import get_close_matches

@dataclass
class PenguinPoorHearingMachine:
    hearing_range: float | int
    """
    From 0.0 to 1.0. Lower the poorer.
    """
    hearing_amount: int = 100

    def hear(self, speech: str = "penguin", fallback_replace: bool = True, say: bool = False):
        from .pengwordladder.pengwordladderset import WORDS
        words = set(map(str.lower, WORDS))
        poor = ""
        for word in speech.lower().split():
            close_matches = get_close_matches(word, words, self.hearing_amount, self.hearing_range)
            if close_matches:
                poor += close_matches[-1] + " "
                print(close_matches[-1], end=" ") if say else None
            else:
                poor += "(What did you say?) " if not fallback_replace else word
                if say:
                    print("(What did you say?)", end=" ") if not fallback_replace else print(word, end=" ")
        return poor


