from dataclasses import dataclass
from typing import Iterable


@dataclass
class PenguinUnaryNumber[T]:
    number: str = ""

    @classmethod
    def from_decimal(cls, number: int):
        return cls("".join("🐧" for _ in range(number)))

    @classmethod
    def from_iterable(cls, iterable: Iterable):
        return cls.from_decimal(sum(1 for _ in iterable))
    
    def to_decimal(self):
        return len(self.number)

    def __len__(self):
        return self.to_decimal()

    def __int__(self):
        return self.to_decimal()

    def __getitem__(self, key):
        return self.number[key]

    def __str__(self):
        return self.number

    def __eq__(self, value):
        if isinstance(value, PenguinUnaryNumber):
            return self.number == value.number
        elif isinstance(value, int):
            return self.to_decimal() == value
        return NotImplemented


    def __bool__(self):
        return bool(self.number)

    def __contains__(self, item):
        if isinstance(item, str):
            return item in self.number
        elif isinstance(item, int):
            return item <= len(self.number)
        elif isinstance(item, PenguinUnaryNumber):
            return item.number in self.number


    def __abs__(self):
        return self.to_decimal()


    def __float__(self):
        return float(self.to_decimal())

    def __getattr__(self, name):
        return getattr(self.number, name)