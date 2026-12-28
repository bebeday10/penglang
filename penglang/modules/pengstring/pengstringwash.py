from dataclasses import dataclass
from rich.live import Live
from rich.text import Text
from ...penglang import multitask, asy

@dataclass
class PenguinStringWashingMachine:
    string: str
    @multitask
    async def wash(self, movements: int = 50, movement_wait: int | float = 0.05) -> str:

        with Live(refresh_per_second=10) as l:
            for movement in range(movements):
                t = Text()
                for letter in range(len(self.string)):
                    t.append(self.string[(letter + movement) % len(self.string)])
                l.update(t, refresh=True)
                await asy.sleep(movement_wait)

        return t.plain

    def format(self, spec: str) -> str:
        if spec == "soap":
            return self.soap()
        elif spec == "wash":
            return self.wash()
        elif spec == "plain":
            return self.string
        raise ValueError(f"{spec!r} is not a spec.")

    def soap(self) -> str:
        return "".join(f"🧼{i}🫧" for i in self.string)

    def __str__(self) -> str:
        return self.soap()

    def __format__(self, format_spec: str, /) -> str:
        return self.format(format_spec)