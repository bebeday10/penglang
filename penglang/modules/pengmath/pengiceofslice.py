from dataclasses import dataclass
from .. import pengerror as pe
from .. import pengsymbol as ps

PenguinIceOfSliceNotANumberError = pe.make_error("PenguinIceOfSliceNotANumberError")
@dataclass
class PenguinIceOfSlice:
    denominator: int = 1
    numerator: int = 0
    @classmethod
    def from_str(cls, string: str):
        numerator, denominator, *_ = string.split("/") if len(string.split("/")) >= 2 else (string.split("/")[0], 1)
        try:
            return cls(int(denominator), int(numerator))
        except ValueError:
            try:
                return cls(int(denominator, 16), int(numerator, 16))
            except ValueError:
                try:
                    return cls(int(denominator, 36), int(numerator, 36))
                except ValueError:
                    try:
                        return cls(int(denominator, 0), int(numerator, 0))
                    except ValueError:
                        raise PenguinIceOfSliceNotANumberError(f"The penguin is extremely confused on what {denominator} and/or {numerator} is.")

    def get(self):
        numerator = self._to_superscript()
        denominator = self._to_subscript()
        return f"{numerator}⁄{denominator}"

    def _to_superscript(self):
        super_map = {"-": "⁻", **dict(zip(map(str, range(10)), ps.superscript_numbers))}
        return "".join(super_map[i] for i in str(self.numerator))

    
    def _to_subscript(self):
        sub_map = {"-": "₋", **dict(zip(map(str, range(10)), ps.subscript_numbers))}
        return "".join(sub_map[i] for i in str(self.denominator))


    def __str__(self):
        return self.get()