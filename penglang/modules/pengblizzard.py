import asyncio
from dataclasses import dataclass

from rich.live import Live
from rich.text import Text

from ..penglang import multitask
from .pengrandom import PenguinIceOfRandom

@dataclass
class PenguinBlizzard:
    lines: int = 10
    variety: int = 50
    width: int = 40
    speed: float | int = 0.05
    
    @multitask
    async def start(self):
        snow_engine = PenguinIceOfRandom(["*", " "], self.width)
        line_carry = []
        for line in range(self.variety):
            line_carry.append(snow_engine.to_no_ice() + "\n")
        with Live(auto_refresh=False) as l:
            while True:
                t = Text()
                for line in range(self.lines):
                    t.append(line_carry[line])
                carryover = line_carry.pop()
                line_carry.insert(0, carryover)
                l.update(t, refresh=True)
                
                await asyncio.sleep(self.speed)

