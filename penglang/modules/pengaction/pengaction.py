from dataclasses import dataclass


@dataclass
class PenguinAction:
    """
    An action, use @, or call it, or ``.exec()``.
    """
    def exec(self):
        ...
    def __matmul__(self, other):
        return self.exec(other)
    def __call__(self, *args, **kwds):
        return self.exec(*args, **kwds)