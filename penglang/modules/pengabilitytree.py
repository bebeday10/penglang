from dataclasses import dataclass
from typing import Hashable, Callable

import readchar
from rich.live import Live
from rich.text import Text


@dataclass
class PenguinAbilityTree[T: Hashable = str, C = int | float]:
    tree_data: dict[T, dict[str, str | dict[str, C] | None | list[T]]]
    """
    Key = name
    value values: desc, parent, children, cost
    """
    current: T
    currencies: dict[str, C]
    position: int = 0
    unlocked: list[T] | None = None
    buy_handler: Callable = lambda item: ...
    down_lock: bool = True
    
    def __post_init__(self):
        if self.unlocked is None:
            self.unlocked = []
        self.previous_positions = []

    def render(self):
        with Live(auto_refresh=False) as l:
            while True:
                t = Text()
                # -- Render currencies now --
                t.append(f"{" | ".join(f"{k}: {v}" for k, v in self.currencies.items())}\n")
                # -- Render tree --
                t.append(self.render_tree())
                # -- Render details --
                t.append("\n\n\n")
                t.append(self.render_details())
                l.update(t, refresh=True)
                # Input
                key = readchar.readkey()
                if key in {readchar.key.ESC, readchar.key.ESC_2}:
                    break
                elif key in {readchar.key.ENTER, readchar.key.ENTER_2}:
                    self.buy_handler(self.current)
                elif key == readchar.key.UP:
                    current_data = self.tree_data[self.current]
                    parent = current_data["parent"]
                    if parent is not None:
                        self.current = parent
                        self.position = self.previous_positions.pop() if self.previous_positions else 0
                elif key == readchar.key.DOWN:
                    if self.down_lock and self.current not in self.unlocked:
                        continue
                    current_data = self.tree_data[self.current]
                    children = current_data["children"]
                    if children is not None:
                        self.current = children[0]
                        self.previous_positions.append(self.position)
                        self.position = 0
                elif key == readchar.key.LEFT:
                    if self.position == 0:
                        continue
                    current_data = self.tree_data[self.current]
                    parent = current_data["parent"]
                    if parent is not None:
                        parent_data = self.tree_data[parent]
                        siblings = parent_data["children"]
                        self.current = siblings[self.position - 1]
                        self.position -= 1
                elif key == readchar.key.RIGHT:
                    current_data = self.tree_data[self.current]
                    parent = current_data["parent"]
                    if parent is not None:
                        parent_data = self.tree_data[parent]
                        siblings = parent_data["children"]
                        if self.position == len(siblings) - 1:
                            continue
                        self.current = siblings[self.position + 1]
                        self.position += 1

            
    def render_tree(self):
        t = Text()
        current = self.tree_data[self.current]
        parent_data = siblings = None
        left = right = 0
        # -- Parents --
        parent = current["parent"]
        if parent is not None:
            parent_data = self.tree_data[parent]
            t.append("⏺\n|\n")
            siblings = parent_data["children"]
            if siblings is not None:
                # -- Identified siblings --
                left = len(siblings[:self.position])
                right = len(siblings[self.position + 1:])
                t.append("—" * ((left + right + 1) * 2))
                t.append("\n")
                t.append(" ".join("|" for _ in range(left + right + 1)))
                t.append("\n")
                t.append("⏺ " * left)
                t.append("⏺", "black on white")
                t.append(" ⏺" * right)
            else:
                t.append("⏺", "black on white")
        else:
            t.append("⏺", "black on white")
        # -- Children --
        t.append("\n")
        children = current["children"]
        if children is not None:

            t.append("  " * left)
            t.append("|\n")
            t.append("  " * left)
            t.append("—" * (len(children) * 2))
            t.append("\n")
            t.append("  " * left)

            t.append(" ".join("|" for _ in range(len(children))))
            t.append("\n")
            t.append("  " * left)
            t.append(" ".join("⏺" for _ in range(len(children))))
            
        return t
    
    def render_details(self):
         t = Text()
         current_data = self.tree_data[self.current]
         t.append(f"{f"{self.current} ":-<50}\n", "bold")
         t.append(current_data["desc"], "italic")
         t.append("\n")
         t.append("-" * 50)
         t.append("\n")
         if self.current in self.unlocked:
             t.append("UNLOCKED ", "bold green")
         else:
             t.append("LOCKED ", "bold red")
         t.append(f"| Cost: {", ".join(f"{k}: {v}" for k, v in current_data["cost"].items())}")
         return t
            
            
                
            
            


