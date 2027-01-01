"""
PengBulletinItem

The actual bulletin.

Has PenguinBulletin.
"""
from ... import penglang as pl
from . import pengbulletinmessage as pbs
from ..pengrandom import pengrandom as pd

class PenguinBulletin:
    """
    Penguin bulletin. The news.
    """
    def __init__(self, body) -> None:
        """
        Make a bulletin.
        Args:
            body: The body of the news line.
        """
        self.config = {
            "bulletin_item": {
                "body": body
            }
        }

    def change_body(self, body) -> None:
        """
        Change the body of the news line.
        Args:
            body: The new body of the news line.

        Returns:
            None: in-place
        """
        self.config["bulletin_item"]["body"] = body

    def change_random_body(self):
        """
        Changes the news line to a random body, the same as in Penguin Bulletin Board.
        Returns:
            None: in-place
        """
        self.config["bulletin_item"]["body"] = f"[{"".join(i for i in pd.random_decisions(**pbs.news))}] {pd.random_decision(*pbs.objects)} are currently {pd.random_decision(*pbs.actions)} {pd.random_decision(*pbs.places)}, and others are {pd.random_decision(*pbs.aftermath)}."

    def get_body(self):
        """
        Get the current body of the news line.
        Returns:
            None: in-place
        """
        return self.config.get("bulletin_item", {}).get("body")

    def __str__(self) -> str:
        return self.config.get("bulletin_item", {}).get("body")