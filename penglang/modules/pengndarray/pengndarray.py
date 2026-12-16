from dataclasses import dataclass

from .pengrray import PenguinRray

@dataclass
class PenguinNDArray[T](PenguinRray):
    
    def __str__(self):
        raise PermissionError("Disclosure prohibited.")

    def __repr__(self):
        raise PermissionError("Disclosure prohibited.")
