import asyncio as asy
from typing import Callable
from .pengrandom import random_decimal
from .. import penglang as pl
from functools import wraps
import inspect
from pathlib import Path
def penguin_deprecation(when_start: str, when_removed: str, replacement: str, func_name: str = "this penguin function"):
    """
    for deprecated functions, use when a function is going to get removed

    Args:
        when_start (str): when it started to be deprecated
        when_removed (str): when it is going to get removed
        replacement (str): a replacement for it
        func_name (str, optional): the function name. Defaults to "this penguin function".
    """
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            pl.say(f"{func_name} has been deprecated since {when_start}. it will be removed on {when_removed}. {replacement}")
            return func(*args, **kwargs)

        return inner
    return decorator

def keep_doing_it(times: int, log: bool = False):
    """
    keep doing a function

    Args:
        times (int): the amount of times
        log (bool, optional): whether to log or not. Defaults to False.
    """
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            result = []
            for i in range(times):
                pl.say(f"this is the {i + 1} time!") if log else None
                result.append(func(*args, **kwargs))

            return tuple(result)

        return inner
    return decorator

# gulf of mexico lang
def penguin_tariff(percentage: int = 0, tariff_inside: bool = False, log_tariff: bool = False):

    
    def decorator(func: Callable):
        @wraps(func)
        def inner(*args, **kwargs):
            print(f"Fighting a tariff... {percentage}% of not receiving anything") if log_tariff else None
            function_file = Path(func.__code__.co_filename).resolve()
            caller = inspect.currentframe().f_back
            if Path(caller.f_code.co_filename).resolve() != function_file or tariff_inside:
                if random_decimal(0, 100) >= percentage:
                    print(f"Tariff successfully fought.") if log_tariff else None
                    return func(*args, **kwargs)
                else:
                    print("Tariff failure. Received nothing. Use your own goods instead.") if log_tariff else None
                    raise PermissionError("Use your own goods.")
            else:
                return func(*args, **kwargs)

        return inner
    return decorator

def penguin_attribute_prohibit(prohibited_attributes: list[str], prohibit_inside: bool = False):
    """
    Prohibits external access to attributes. Only use on ``__getattribute__`` in a class.  
    Private (leading double underscores with at max 1 trailing underscore) get mangled first.  
    Only works if the caller and the file of the class are in **different** files.
    Args:
        prohibited_attributes: The attributes to prohibit. Accessing these will result in a PermissionError.
        prohibit_inside: Whether internal access also get prohibited. Defaults to False.

    Returns:
        Callable: Decorated ``__getattribute__``.
    """
    def decorator(func: Callable):
        @wraps(func)
        def inner(self, name):
            if name in prohibited_attributes:
                function_file = Path(func.__code__.co_filename).resolve()
                caller = inspect.currentframe().f_back
                if Path(caller.f_code.co_filename).resolve() != function_file or prohibit_inside:
                    raise PermissionError(f"Underlying {name!r} not allowed to touch.")

            return func(self, name)


        return inner
    return decorator
