from dataclasses import dataclass
from typing import Iterable

from . import penguin_largest_power
from .pengmath import penguin_get_digits
from ..pengiterable import list_to_dict

@dataclass
class PenguinAnyBaseNumberMachine:
    symbols: list
    base: int | None = None
    
    def __post_init__(self):
        if self.base is None:
            self.base = len(self.symbols)
        self.base_10_key = list_to_dict(self.symbols, None, "itemtoindex")

    def convert_to_base_10(self, number: Iterable):
        base_10_num = 0
        position = 1
        for digit in number[::-1]:
            base_10_num += self.base_10_key[digit] * position
            position = position * self.base if position != 1 else self.base

            
        return base_10_num
    
    def from_base_10(self, number: int):
        
        num = ""
        _, power = penguin_largest_power(number, self.base)
        position = 1
        
        for digit in range(power):
            this_digit = number % (position * self.base)
            num = self.symbols[this_digit // position] + num
            position = position * self.base if position != 1 else self.base

        
        return num

    def __getitem__(self, item):
        return self.symbols[item]
    
    def __contains__(self, item):
        return item in self.symbols

