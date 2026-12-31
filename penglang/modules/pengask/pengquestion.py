"""PengQuestion

Has PenguinQuestions. ``input()`` wrapper.
"""
from dataclasses import dataclass
@dataclass
class PenguinQuestion:
    """
    Penguin question.
    
    ``input`` wrapper.
    """
    question: str = ""

    def ask(self):
        """
        Ask question set in the question field.
        Returns:
            str: answer to the question
        """
        return input(self.question)