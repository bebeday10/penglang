"""
PengCardAdvanced

Has PenguinAdvancedCard for advanced users.
"""
from typing import Literal, Any

from rich.markdown import Markdown as md
from ... import penglang as pl

class PenguinAdvancedCard:
    """
    When the penguin card was too basic so you needed an advanced version.
    """
    def __init__(self, body: str, title: str, color: str) -> None:
        """
        Makes an advanced card.
        Args:
            body (str): The body of said advanced card. Markdown supported.
            title (str): The title of said advanced card. Penguins see this first at the top.
            color (str): The color of said advanced card. ``rich`` color or ``#RRGGBB``.
        """
        lines: list[str] = body.splitlines()
        self.config = {
            "advanced card": {
                "body": lines,
                "title": title,
                "color": color,
                "cursor": 0,
                "pins": {}
            }
        }
        self.body: list[str] = lines
        self.title: str = title
        self.color: str = color
        self.cursor: int = 0
        """
        the cursor. line 1 is 0. please read the wiki page Penguin's Friends on the GitHub repo for more info
        https://github.com/bebeday10/penglang/wiki/Penguin%27s%20Friends
        
        where ever you write this cursor will write on that line.
        """
        self.pins: dict = {}



    def show_card(self):
        """
        shows the card in Markdown in a box.
        """
        self._update_vars()
        body = "\n".join(f"{i}  " for i in self.body)

        pl.say_in_a_box(
            md(body),
            self.title,
            self.color
        )

    def change_cursor_line(self, line: int):
        """
        changes the cursor line in the lines.

        Args:
            line (int): the line to let the cursor go
            
        Returns:
            None: inplace
        """
        self.config["advanced card"]["cursor"] = line
        self._update_vars()

    def get_cursor(self):
        """
        Get the line number the cursor is currently at.
        Returns:
            int: line number.
        """
        self._update_vars()
        return self.cursor

    def get_body(self):
        """
        Get the actual body.
        Returns:
            list[str]: list of individual lines of the body.
        """
        self._update_vars()
        return self.body

    def insert_line(self, where: int = -1, line: str = "penguin"):
        """
        insert a new line in the body.

        Args:
            where (int): the place to insert the line. Based on line numbers. ``-1`` = last line
            line (str): the new line to insert
            
        Returns:
            None: in-place
        """
        self._update_vars()
        self.config["advanced card"]["body"].insert(where, line) if where != -1 else self.config["advanced card"]["body"].append(line)

    def upper(self):
        """
        Turn the entire card body and title into ALL CAPS.
        
        Returns:
            None: inplace
        """
        self._update_vars()
        self.config["advanced card"]["body"] = [line.upper() for line in self.body]
        self.config["advanced card"]["title"] = self.title.upper()

    def unpenguin(self):
        """
        Attempt to unpenguinize the card.
        Returns:
            None: in-place
        """
        self.config["advanced card"]["body"] = ["Unfortunately cards do not have memory and cannot help"]

    def add_pin(self, pin_name, pin_line):
        """
        Add a pin to the card where the cursor can go to.
        Args:
            pin_name: Name of the pin to address it.
            pin_line: The location of the pin.

        Returns:
            None: inplace.
        """
        self.config["advanced card"]["pins"][pin_name] = pin_line

    def get_pin(self, pin_name):
        """
        Get a pin by referring to its name.
        Args:
            pin_name: Name of the pin to be addressed.

        Returns:
            int: Line number.
        """
        self._update_vars()
        return self.pins.get(pin_name, 0)

    def insert_bullet_point(self, where: int = -1, line: str = "penguin", deep: int = 0):
        """
        insert a bullet point.

        Args:
            where (int): the place to insert the bullet point. Based on line numbers
            line (str): the point body to insert
            deep (int): how deep the point is. useful for nested bullets.
        """
        self._update_vars()
        self.config["advanced card"]["body"].insert(where, f"{"    "*deep}- {line}")

    def reverse(self, type: Literal["line", "word", "letter"] = "line", in_place = True):
        """
        reverse everything

        Args:
            type (Literal["line", "word", "letter"], optional): the type, "line", "word", "letter". Defaults to "line".
            in_place (bool, optional): whether to edit it directly. Defaults to True.

        Returns:
            list[str]: the result.
        """
        self._update_vars()
        match type:
            case "line":
                self.config["advanced card"]["body"] = self.body[::-1] if in_place else self.body
            
            case "word":
                rev_word = [" ".join(lines.split()[::-1]) for lines in self.body]
                self.config["advanced card"]["body"] = rev_word if in_place else self.body

            case "letter":
                rev_letter = [lines[::-1] for lines in self.body]
                self.config["advanced card"]["body"] = rev_letter if in_place else self.body

        return self.body[::-1] if type == "line" else rev_word if type == "word" else rev_letter if type == "letter" else None

    def penguin(self):
        """
        penguinize the body and the title.
        Returns:
            None: inplace
        """
        self._update_vars()
        self.config["advanced card"]["body"] = ["".join("🐧" for _ in lines) for lines in self.body]
        self.config["advanced card"]["title"] = " ".join("🐧" for _ in self.title)

    def _update_vars(self):
        """
        Updates the variables based on the config dictionary.
        Returns:
            None: in-place
        """
        self.card = self.config.get("advanced card", {})
        self.body = self.card.get("body", [])
        self.title = self.card.get("title", "")
        self.color = self.card.get("color", "")
        self.cursor = self.card.get("cursor", "")
        self.pins = self.card.get("pins", {})

    def _get_var[T = None](self, var: str, default: T = None) -> Any | T:
        """
        Get variable from config dictionary. Not tied to dictionary.
        Args:
            var (str): name of variable.
            default (Any | None): the default when the config doesn't exist.

        Returns:

        """
        self.card = self.config.get("advanced card", {})
        return self.card.get(var, default)
        