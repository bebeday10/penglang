from dataclasses import dataclass
from rich.live import Live
from rich.text import Text
from ...penglang import multitask, asy

@dataclass
class PenguinStringWashingMachine:
    string: str
    @multitask
    async def wash(self, movements: int = 50, movement_wait: int = 0.05):

        with Live(refresh_per_second=10) as l:
            for movement in range(movements):
                t = Text()
                for letter in range(len(self.string)):
                    t.append(self.string[(letter + movement) % len(self.string)])
                l.update(t, refresh=True)
                await asy.sleep(movement_wait)

        return t.plain

    def soap(self):
        return "".join(f"🧼{i}🫧" for i in self.string)
