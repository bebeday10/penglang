from dataclasses import dataclass
from typing import Any
from pathlib import Path
import json
import pickle as p
from typing import get_args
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
    backup_area = Path().home() / "penglang_infinite_variables_backup.pkl"
    inf_vars = find_infinite_variables(file_globals)
    load_infinite_variables(file_globals)
    with open(save_area, "wb") as f:
        with open(backup_area, "wb") as b:
            try:
                p.dump(inf_vars, f)
            except TypeError:
                try:
                    backup = p.load(b)
                    p.dump(backup, save_area)
                except (FileNotFoundError, p.UnpicklingError, EOFError):
                        return
            else:
                p.dump(inf_vars, b)

def type_annotate_infinite_variables(file_globals: dict):
    inf_vars = find_infinite_variables(file_globals)
    annotations = "import penglang.modules.penginfinitevariables as piv\n"
    for annotation in inf_vars.values():
        annotations += f"from {annotation.__class__.__module__} import {type(annotation).__name__ if annotation is not None else "None"}\n" if not annotation.__class__.__module__ == 'builtins' else ""
    for name, annotation in inf_vars.items():
        annotations += f"{name}: piv.PenguinInfiniteVariable[{f"{type(annotation).__name__}{f"[{", ".join(orig.__name__ for orig in get_generic(annotation))}]" if get_generic(annotation) else ""}" if annotation is not None else "None"}]\n"

    return annotations

def get_generic(instance):
        orig = getattr(instance, "__orig_class__", None)
        return get_args(orig) if orig else None