from dataclasses import dataclass
from typing import Literal
from rich.live import Live
from rich.text import Text
import readchar as rc

from .pengcustomersupport import PenguinCustomerSupport

@dataclass
class PenguinIceOfAutoMachine:
    mode: Literal[
        "words",
        "letters"
    ] = "words"
    model: int = 2
    auto_complete_amount: int = 10
    file: str = "penguin.txt"
    text: str = ""
    auto_complete: str = ""

    def start_icing(self):
        with Live(auto_refresh=False) as l:
            while True:
                # -- Render --
                t = Text()
                t.append("Penguin Ice Of Auto Machine 🐧🧊🤖\n\n")
                t.append(f"{self.file} | Current mode: {self.mode} | Current model: {self.model} | Auto-complete amount: {self.auto_complete_amount}\n\n")
                t.append(self.text)
                t.append(" ", "black on white")
                t.append(self.auto_complete, "bright_black")
                t.append("\n\n")
                t.append("Ctrl+L Complete | Ctrl+S Save | ⭾ Add 4 Spaces | ↳ New Line | Ctrl+M Toggle Mode | Ctrl+I Increase Model | Ctrl+D Decrease Model | Ctrl+O Increase AC amount | Ctrl+P Decrease AC amount | Esc Exit")
                l.update(t, refresh=True)
                # -- Control --
                key = rc.readkey()

                if key == rc.key.CTRL_L:
                    self.text += self.auto_complete
                elif key == rc.key.CTRL_S:
                    with open(self.file, "w", encoding="utf-8") as f:
                        f.write(self.text)

                elif key == rc.key.TAB:
                    self.text += "    "

                elif key == rc.key.CTRL_I:
                    self.model += 1

                elif key == rc.key.CTRL_D:
                    self.model -= 1
                elif key == rc.key.ENTER or key == rc.key.ENTER_2:
                    self.text += "\n"
                elif key == rc.key.CTRL_M:
                    self.mode = "words" if self.mode == "letters" else "letters"


                elif key == rc.key.ESC or key == rc.key.ESC_2:
                    break
                elif key == rc.key.CTRL_O:
                    self.auto_complete_amount += 1
                elif key == rc.key.CTRL_P:
                    self.auto_complete_amount -= 1
                elif key == rc.key.BACKSPACE:
                    self.text = self.text[:-1]
                else:
                    self.text += key


                completer = PenguinCustomerSupport(self.text, self.model, False)
                completer.brain = completer.to_customer_support_brain(False, True, self.mode)
                self.auto_complete = " " + " ".join(completer.talk_to_customer_support(
                    self.auto_complete_amount,
                    return_instead=True,
                    prequestion=self.text,
                    no_clean=True
                )[1:])


                
                