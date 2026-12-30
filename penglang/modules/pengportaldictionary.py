from dataclasses import dataclass
from typing import Callable, Literal, Iterable, Hashable

from .pengerror import make_error
from copy import copy
from .pengiterable import invert_the_dict
PenguinNonexistentError = make_error("PenguinNonexistentError")
@dataclass
class PenguinPortalDictionary[T: Hashable, U]:
    """
    The penguin portal dictionary. Use @ as first item in source dictionary tuple values, starting from the top of the source dictionary.
    """
    source_dictionary: dict[T, U | tuple[T | Literal["@"], ...]]
    location: list[T] | None = None
    
    def __post_init__(self):
        self.location = self.location or []

    def travel(self, key: T):
        try: value = self.source_dictionary[key]
        except KeyError as e: raise PenguinNonexistentError(f"value {e!r} doesn't exist") from e
        self.location.append(key)
        if self.is_portal(value):
            self.parse_portal(value[1:])


            
    def get(self, locations: list[T] | None = None):
        locations = copy(locations or self.location)
        travelling = copy(self.source_dictionary)
        while locations:
            for i, key in enumerate(copy(locations)):
                if self.is_portal(travelling[key]):
                    locations = list(travelling[key][1:]) + locations[1:]
                    travelling = copy(self.source_dictionary)
                    break
                travelling = travelling[key]
                locations.pop(0)
        return travelling
        
    def is_portal(self, key: U | tuple[U, ...]):
        if isinstance(key, tuple):
            if key[0] == "@":
                return True
            
        return False

    def parse_portal(self, key: T):
        for location in key:
            self.travel(location)
    
    def resolve(self, locations: list[T] | None = None):
        locations = copy(locations or self.location)
        resolved = []
        travelling = copy(self.source_dictionary)
        while locations:
            for i, key in enumerate(copy(locations)):
                if self.is_portal(travelling[key]):
                    locations = list(travelling[key][1:]) + locations[1:]
                    travelling = copy(self.source_dictionary)
                    resolved = []
                    break
                travelling = travelling[key]
                resolved.append(locations[0])
                locations.pop(0)

        return resolved
        
    def location_reset(self):
        self.location = []
        
    def update(self, func: Callable):
        actual = self.source_dictionary

        for key in self.resolve()[:-1]:
            actual = actual[key]

        actual[self.resolve()[-1]] = func(actual[self.resolve()[-1]])
        
    def plain(self, item: dict | None = None):
        item = copy(item or self.source_dictionary)
        for k, v in item.items():
           if isinstance(v, dict):
               item[k] = self.plain(v)
           elif self.is_portal(v):
               resolved = self.resolve(list(v[1:]))
               actual = copy(self.source_dictionary)
               for key in resolved:
                   actual = actual[key]
               item[k] = self.plain(actual)        
        return item
        
        
    def __str__(self) -> str:
        return str(self.plain())
    
    def __format__(self, format_spec: str, /) -> str:
        if format_spec == "raw":
            return str(self.source_dictionary)
        elif format_spec == "plain":
            return str(self.plain())
        else:
            raise ValueError(f"spec {format_spec!r} invalid")

    def __getitem__(self, item: T):
        return PenguinPortalDictionary(self.source_dictionary, [*self.location, item])