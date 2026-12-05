from dataclasses import dataclass

from ..penglang import PenguinError
from . import pengerror as pe
from . import pengiterable as pi
PenguinNotInSocialLadderError = pe.make_error("PenguinNotInSocialLadderError", PenguinError)

@dataclass
class PenguinSocialLadder[T]:
    ladder: list[T]

    def get_higher_ladder(self, a: T, b: T) -> T | None:
        if a not in self.ladder or b not in self.ladder:
            raise PenguinNotInSocialLadderError("An item is not in the ladder.")
        ladder_numbered = pi.list_to_dict(self.ladder, None, "itemtoindex")
        a_level = ladder_numbered[a]
        b_level = ladder_numbered[b]
        if a_level < b_level:
            return a
        elif b_level < a_level:
            return b
        else: # provided both are the same item
            return None

    def get_lower_ladder(self, a: T, b: T) -> T | None:
        result = self.get_higher_ladder(a, b)

        if result == a:
            return b
        elif result == b:
            return a

    def append(self, item: T):
        self.ladder.append(item)

    def prepend(self, item: T):
        self.ladder.insert(0, item)

    def insert_before(self, before: T, item: T):
        ladder_numbered = pi.list_to_dict(self.ladder, None, "itemtoindex")
        try:
            self.ladder.insert(ladder_numbered[before], item)
        except KeyError:
            raise PenguinNotInSocialLadderError(f"{item!r} is not in the ladder.")

    def insert_after(self, after: T, item: T):
        ladder_numbered = pi.list_to_dict(self.ladder, None, "itemtoindex")
        try:
            if ladder_numbered[after] + 1 == len(self.ladder):
                self.ladder.append(item)
            else:
                self.ladder.insert(ladder_numbered[after] + 1, item)
        except KeyError:
            raise PenguinNotInSocialLadderError(f"{item!r} is not in the ladder.")

    def in_social_ladder(self, item):
        return item in self.ladder

    def __contains__(self, item):
        return self.in_social_ladder(item)

    def __len__(self):
        return len(self.ladder)

    def __bool__(self):
        return bool(self.ladder)

    def __str__(self):
        return "\n".join(f"{i}. {item}" for i, item in enumerate(self.ladder, 1))