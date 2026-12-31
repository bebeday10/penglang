"""
PengSayAction

Has PenguinSayAction.
"""
from dataclasses import dataclass
from rich import print

@dataclass
class PenguinSayAction:
    """
    PenguinSayAction lets penguins say stuff their *own* way.
    
    Args:
        default_speech (str): If user doesn't provide speech, use this instead. Defaults to "".
        separator (str): The separator between arguments. Defaults to "".
        surrounding (str): The speech surrounding the original speech on both left and right sides. Defaults to "".
        upper (bool): Whether the speech should be in ALL CAPS. Defaults to False.
    """
    default_speech: str = ""
    separator: str = ""
    surrounding: str = ""
    upper: bool = False
    def exec(self, speech: str | None = None, *extra):
        """
        Say something (customized).
        Args:
            speech (str | None): The speech to output to the ice.
            *extra: The continuation of said speech.

        Returns:
            None: Nothing.
        """
        speech = self.separator.join([speech, *extra]) or self.default_speech
        speech = speech.upper() if self.upper else speech
        print(f"{self.surrounding}{speech}{self.surrounding}")