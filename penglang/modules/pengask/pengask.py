"""PengAsk

Has PenguinAsker; asks questions.
"""
from dataclasses import dataclass
from . import pengquestion as pq
from ... import penglang as pl

@dataclass
class PenguinAsker:
    """
    Penguin asker. Ask questions.
    
    Args:
        questions (dict[str, str]): Dictionary of question to answer. Answer placeholder is {answer} (make sure not to put as formatted string).
    Examples:
        {
            "question": "{answer} is cool"
        }
    """
    questions: dict[str, str]

    def ask_questions(self) -> list[str]:
        """
        Ask the questions set in this instance.

        Questions will appear in the terminal and the user has to type out their answer.
        Returns:
            list[str]: the answers to the question.
        """
        answers = []

        for question, answer in self.questions.items():
            question_answer = pq.PenguinQuestion(question).ask()
            answers.append(question_answer)
            if answer:
                pl.say(answer.format(answer=question_answer))

        return answers

    def __str__(self):
        return ", ".join(self.ask_questions())