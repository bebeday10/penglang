"""PengCard

Includes PenguinCard.
"""
import json
from typing import Any, Literal

from ..pengprint import better_say

from ... import penglang as pl, say_in_a_box
from rich.markdown import Markdown as md

class PenguinCard:
    """
    PenguinCard.
    
    Show penguins fancy Markdown in a box.
    """
    def __init__(self,
                body: str,
                type: str,
                title: str = "Card",
                color: str = "bright_blue",
                show_type: bool = True,
                    ) -> None:
        """
        Make a penguin card.
        Args:
            body (str): The body of the card. (Markdown)
            type (str): The type of the card.
            title (str): The title of the card.
            color (str): Color of the card. Supports ``rich`` colors or ``#RRGGBB``.
            show_type (bool): Whether to show the type of the card when shown.
        """
        self.config: dict[str, dict[str, md]] = {
            "card": {
                "body": body,
                "type": type,
                "show_type": show_type,
                "title": title,
                'color': color,
            }
        }

    def show_card(self, log: bool = True) -> md:
        """
        Show the card. Also returns the body.
        Args:
            log: Whether to show the card.

        Returns:
            str: The body of the card.
        """
        card = self.config.get("card")

        say_in_a_box(
                    md(card.get("body", "") + (card.get("type", "") if card.get("show_type", True) else "")),
                   card.get("title", "Card"), card.get("color", "bright_blue")) if log else None
        return card.get("body")
    
    def change_config(self, config_what: str, config_to: Any):
        """
        Change configuration.
        Args:
            config_what (str): Name of the configuration.
            config_to (Any): Configure the configuration to this.

        Returns:
            None: in-place
        """
        card = self.config.get("card")
        card[config_what] = config_to

    def upper(self) -> PenguinCard:
        """
        Make the whole card body uppercase.
        Returns:
            PenguinCard: in-place, but also returns self.
        """
        body = self.config.get("card", {}).get("body", "")

        self.config["card"]["body"] = body.upper()

        return self

    def reverse(self) -> PenguinCard:
        """
        Reverse the entire card body by letter. Doesn't account for Markdown.
        Returns:
            PenguinCard: in-place, but also returns self.
        """
        body = self.config.get("card", {}).get("body", "")
        self.config["card"]["body"] = body[::-1]

        return self
    
    def penguin(self) -> PenguinCard:
        """
        Turns every letter into ``penguin`` separated by a comma.
        Returns:
            PenguinCard: in-place, but also returns self.
        """
        body = self.config.get("card", {}).get("body", "")
        self.config["card"]["body"] = ", ".join("penguin" for _ in enumerate(body))

        return self
    
    def export(self, filename: str, export_as: Literal["md", "json"] = "md"):
        """
        Export card body to file with Markdown or dump config to JSON.
        Args:
            filename (str): Filename to export to.
            export_as (Literal["md", "json"]): Export as Markdown or JSON.

        Returns:
            None: in-place
        """
        if export_as == "md":
            with open(filename, "w", encoding="utf-8") as f:
                f.write(self.config.get("card", {}).get("body"))

        elif export_as == "json":
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)

    def __add__(self, other: str | PenguinCard) -> PenguinCard:
        if isinstance(other, str):
            card: dict[str, md] | None = self.config.get("card")
            body: str = card.get("body", "")

            return PenguinCard(body + other, type=card.get("type"), show_type=card.get("show_type"))
        
        elif isinstance(other, PenguinCard):
            card: dict[str, md] | None = self.config.get("card")
            body: str = card.get("body", "")
            other_card = other.config.get("card", {})
            other_body = other.config.get("card", {}).get("body", "")

            return PenguinCard(body + other_body, card.get("type", "") + other_card.get("type"))


