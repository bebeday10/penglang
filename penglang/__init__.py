__version__ = "1.2.0"

from .penglang import *
from . import modules
from .modules.penginfinitevariables import save_infinite_variables, load_infinite_variables
import atexit
import __main__
INFINITE_VARIABLES = True
if INFINITE_VARIABLES:
    file_globals = vars(__main__)
    load_infinite_variables(file_globals)
    atexit.register(save_infinite_variables, file_globals)
SHOW_LOGS = False

if SHOW_LOGS:
    print(f"PengLang initialized, version {__version__}")
