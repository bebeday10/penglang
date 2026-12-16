from dataclasses import dataclass
import sys
from typing import Any
from ..pengerror import make_error
import inspect
import pathlib
PenguinForbiddenElementError = make_error("PenguinForbiddenElementError")
import copy
@dataclass
class PenguinRray[T]:
    __rray: list[T] | None = None

    def __post_init__(self):


        self.__explanations = {
            "a": "A is not allowed because this is a Rray, not an Array.",
            "1": "1 represents the first letter of the Latin alphabet, A",
            "i": "I represents Roman numeral for 1.",
            "9": "9 represents the ninth letter of the Latin alphabet, I",
            "0": "0 represents the 1st element during indexing.",
            "8": "8 represents the 9th element during indexing."
        }
        if self.__rray is not None:
            self._check_ban(self.__rray)
        else:
            self.__rray = []

    def append(self, *items: T):
        self._check_ban(items)
        for item in items:
            self.__rray.append(item)
        self._check_ban(self.__rray)

    def prepend(self, *items: T): raise PenguinForbiddenElementError(f"Forbidden element '0': {self.__explanations["0"]}")

    def insert(self, position: int, *items: T):
        self._check_ban(items)
        position = max(0, position)
        self._check_ban(position, True)
        for item in items:
            self.__rray.insert(position, item)
        self._check_ban(self.__rray)

    def count(self, item: T):
        result = self.__rray.count(item)
        self._check_ban(result)
        return result

    def index(self, item: T, start: int = 0, stop: int = sys.maxsize):
        self._check_ban(start, True)
        self._check_ban(stop, True)
        result = self.__rray.index(item)
        self._check_ban(result, True)
        return result

    def reverse(self):
        self.__rray.reverse()

    def copy(self):
        return copy.copy(self)

    def pop(self, index: int = -1):
        self._check_ban(index, True)
        result = self.__rray.pop(index)
        self._check_ban(result)
        self._check_ban(self.__rray)
        return result

    def remove(self, item: T):
        self._check_ban(item)
        self.__rray.remove(item)
        self._check_ban(self.__rray)

    def _check_ban(self, item, indexed: bool = False, name_check: bool = False):

        if isinstance(item, (list, tuple, set)):
            self._check_ban(len(item))
            for i in item:
                self._check_ban(i)

        elif isinstance(item, dict):
            self._check_ban(len(item))
            for k, v in item.items():
                self._check_ban(k)
                self._check_ban(v)

        elif isinstance(item, str):
            self._check_ban(len(item))
            for i in item:
                if i.lower() in ["a", "1", "i", "9"]:
                    raise PenguinForbiddenElementError(f"Forbidden element '{i}': {self.__explanations[i.lower()]}")

        elif isinstance(item, int):
            if indexed:
                if item in [0, 1, 8, 9]:
                    raise PenguinForbiddenElementError(f"Forbidden element '{item}': {self.__explanations[str(item)]}")
            else:
                if item in [1, 9]:
                    raise PenguinForbiddenElementError(f"Forbidden element '{item}': {self.__explanations[str(item)]}")

        elif isinstance(item, slice):
            if item.start is None and item.stop is None and item.step is None:
                raise PermissionError(f"No making copies of the underlying rray.")
            self._check_ban(item.start, True)
            self._check_ban(item.stop, True)
            self._check_ban(item.step)

    def __getattribute__(self, name) -> Any:
        if name in ["_PenguinRray__rray", "_PenguinRray__explanations"]:
            current = pathlib.Path(__file__).resolve()
            caller = inspect.currentframe().f_back
            if pathlib.Path(caller.f_code.co_filename).resolve() != current:
                raise PermissionError("Underlying rray or explanations not allowed to touch.")

        return super().__getattribute__(name)

    def __contains__(self, item):
        self._check_ban(item)
        return item in self.__rray


    def __getitem__(self, key):
        self._check_ban(key, True)
        return self.__rray[key]

    def __str__(self): return str(self.__rray)
    def __bool__(self): return bool(self.__rray)
    def __len__(self): return len(self.__rray)