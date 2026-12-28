import time
from typing import Literal
days = [
    "Friday",
    "Saturday",
    "Sunday",
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
]
def get_day_from_seconds_since_epoch(time_in_secs: float | int) -> str:
    current_week = time_in_secs % (86400 * len(days))
    current_day_in_the_week = current_week // 86400

    return days[int(current_day_in_the_week - 1)]

def get_current_day() -> str:
    return get_day_from_seconds_since_epoch(time.time())

def get_preferred_clock_time() -> Literal['10:10']:
    return "10:10"