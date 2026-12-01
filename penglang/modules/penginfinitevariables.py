from dataclasses import dataclass
from typing import Any
from pathlib import Path
import json
import pickle as p
@dataclass
class PenguinInfiniteVariable[T]:
    variable: T

    def __str__(self):
        return str(self.variable)

    def __len__(self):
        return len(self.variable)

    def __bool__(self):
        return bool(self.variable)

    def __matmul__(self, other):
        return self.variable @ other

    def __contains__(self, item):
        return item in self.variable

    def __int__(self):
        return int(self.variable)

    def __call__(self, *args, **kwds):
        return self.variable(*args, **kwds)
    
    def __getattr__(self, name):
        return getattr(self.variable, name)
def find_infinite_variables(file_globals: dict):
    return {k: v.variable for k, v in file_globals.items() if type(v) == PenguinInfiniteVariable}
def load_infinite_variables(file_globals: dict):
    save_area = Path().home() / "penglang_infinite_variables.pkl"
    try:
        with open(save_area, "rb") as f:
            data: dict = p.load(f)
    except (FileNotFoundError, p.UnpicklingError, EOFError):
        return
    infed_data = {k: PenguinInfiniteVariable(v) for k, v in data.items()}
    file_globals.update(infed_data)
    
def save_infinite_variables(file_globals: dict):
    save_area = Path().home() / "penglang_infinite_variables.pkl"
    inf_vars = find_infinite_variables(file_globals)
    load_infinite_variables(file_globals)
    with open(save_area, "wb") as f:
        p.dump(inf_vars, f)

def type_annotate_infinite_variables(file_globals: dict):
    inf_vars = find_infinite_variables(file_globals)
    annotations = "import penglang.modules.penginfinitevariables as piv\n"

    for name, annotation in inf_vars.items():
        annotations += f"{name}: piv.PenguinInfiniteVariable[{type(annotation).__name__ if annotation is not None else "None"}]\n"

    return annotations