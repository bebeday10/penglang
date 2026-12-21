from dataclasses import dataclass
from typing import Any
from . import pengiterable as pi
from random import choice
from psutil import boot_time
from . import pengbluescreen as pbs
from . import pengfood as pf
from . import pengfancywindow as pfw
from . import pengcursor as pc
from . import pengjoke as pj
from . import pengduckviruscheck as pdvc
from .. import penglang as pl
from pathlib import Path
from . import pengwordladder as pwl
root = Path(__file__).resolve().parent
@dataclass
class PenguinCourtIterableLadderCurrentButtonNoteOfWeatherCustomerTimeNetMachineCustomerBluescreenAntDishTriangleScalingWindowPastMovementCursorJokeFishDuckSupportAntNDToneIceOfVendingVendingCurrentBagImagePatternWordPenguinToneMetroCheckerDuckMozzarellaImageCrowdCustomerMachineMathMozzarellaIterable[T]:
    court_area: str = "Penguinland"
    iterable_ladder: list[T] | None = None
    current: list[T] | None = None
    weather_customer_notes: list[T] | None = None
    time_netting: bool = False
    current_time_net: float = 0.0
    dish: pf.PenguinDish | None = None
    manager: pfw.PenguinFancyWindowManager | None = None
    cursor: pc.PenguinCursor | None = None
    app_icon: str | None = None

    def __post_init__(self):
        self.iterable_ladder = self.iterable_ladder or []
        self.current = self.current or ["flowing", "not flowing", "into the sea"]
        self.weather_customer_notes = self.weather_customer_notes or [
            "Today's weather did not match my feelings. 1 star.",
            "The weather was sunny. I could play. 4 stars.",
            "I was going to a restaurant, and there was a rainbow infront of me. 5 stars.",
            "I do not condone raining. 1 star.",
            "They should know I am allergic to water. Are they trying to hurt me?! Do not recommend. 0 stars."
        ]
        self.manager = self.manager or pfw.PenguinFancyWindowManager()
        self.cursor = self.cursor or pc.PenguinCursor({"x": 0, "y": 0})
        self.check_on_penguin_ant_metro_tone = self.penguin_ant_metro_tone_access

    def get_higher_ladder(self, a: T, b: T) -> T | None:
        if a not in self.iterable_ladder or b not in self.iterable_ladder:
            raise ValueError("An item is not in the ladder.")
        ladder_numbered = pi.list_to_dict(self.iterable_ladder, None, "itemtoindex")
        a_level = ladder_numbered[a]
        b_level = ladder_numbered[b]
        if a_level < b_level:
            return a
        elif b_level < a_level:
            return b
        else: # provided both are the same item
            return None

    def press_button(self):
        return choice(self.current)

    def read_note_of_crowd_weather_customer(self):
        pbs.PenguinBluescreen("Crowd weather customer has bluescreened.", error_code="CUSTOMER_FAINT_FATAL", recovery_message="Customer is recovering...", recovery_percentage=43.54).bluescreen()
        return choice(self.weather_customer_notes)

    def time_net(self):
        self.current_time_net += boot_time()
        self.time_netting = not self.time_netting

    def make_ant_dish(self):
        recipe = pf.PenguinFoodRecipe("Ant dish", {"Grains of rice": 2})
        machine = pf.PenguinFoodMachine({"Grains of rice": 2}, [recipe])
        food = machine.make_food("Ant dish")

        self.dish = pf.PenguinDish(food)

    def receive_dish(self): return self.dish

    def triangle_scaling_window(self):
        window = pfw.PenguinFancyWindow(window_title="Penguin Triangle Scaling Window")
        window.when_closed(self.manager.destroy)
        window.add_button("scale", text="Scale the triangle", side="top")
        window.app_icon(self.app_icon) if self.app_icon is not None else None
    

    def movement_cursor(self, direction: Any, movement: int):
        self.cursor.move(direction, movement)

    def joke(self):
        pj.PenguinJokeMachine().joke()

    def fish_duck_support(self):
        pdvc.PenguinRubberDuckFishVirusChecker("Fish duck").talk_to_duck()

    def penguin_ant_metro_tone_access(self):
        raise PermissionError("Penguin ant metro tone access prohibited.")


    def vending(self):
        pl.say("vending vending")

    def bag_image(self):
        window = pfw.PenguinImageWindow(image_path=root / "current_bag.png", window_title="Penguin Current Bag Image", destroy_manager=self.manager)
        window.app_icon(self.app_icon)if self.app_icon is not None else None

    def duck_math_mozzarella_iterable_image(self):
        window = pfw.PenguinImageWindow(image_path=root / "duck_math_mozzarella_iterable.png", window_title="Penguin Duck Math Mozzarella Iterable Image", destroy_manager=self.manager)
        window.app_icon(self.app_icon)if self.app_icon is not None else None

    def run_manager(self):
        self.manager.run()

    def word_pattern(self, a: str, b: str, log: bool = False):
        return pwl.PenguinWordLadder(a, b).bot_play(log)
    def __getitem__(self, key):
        return self.iterable_ladder[key]