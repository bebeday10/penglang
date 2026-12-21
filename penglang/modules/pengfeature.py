from dataclasses import dataclass
import random


@dataclass
class PenguinFeatureMachine:
    names: list[str] | None = None
    def __post_init__(self):
        self.names = self.names or [
            "Penguin",
            "Vending",
            "Coffee",
            "Cursor",
            "IceOf",
            "Machine",
            "Box",
            "Fish",
            "Of",
            "Stuff",
            "Joke",
            "Feature",
            "Social",
            "Word",
            "Ladder",
            "Crowd",
            "Thing",
            "String",
            "Washer",
            "Bluescreen",
            "Day",
            "Time",
            "Since",
            "Epoch",
            "Current",
            "Weather",
            "Duck",
            "FishVirus",
            "Checker",
            "Set",
            "Symbol",
            "Error",
            "Maker",
            "Integer",
            "Scaling",
            "Iterable",
            "MustFollow",
            "Image",
            "Trust",
            "Court",
            "Rectangle",
            "Triangle",
            "Shape",
            "Telephone",
            "Size",
            "Story",
            "Tone",
            "Workplace",
            "Ride",
            "GuideBar",
            "Mozzarella",
            "Net",
            "Speech",
            "Typewrite",
            "Racing",
            "Past",
            "Note",
            "Safe",
            "Coin",
            "Place",
            "Math",
            "Pattern",
            "Bag",
            "Dish",
            "Food",
            "Window",
            "Button",
            "Customer",
            "Support",
            "Card",
            "Bulletin",
            "Enemy",
            "Ant",
            "Ask",
            "Place",
            "ND",
            "Rray",
            "Array",
            "Action",
            "Movement",
            "Metro",
            "Counter",
            "Key",
            "Example"
        ]

    def get(self, times: int = 3):
        return "".join(random.choices(self.names, k=times))

    def __str__(self):
        return self.get()

    def __len__(self):
        return len(self.names)

    def __contains__(self, item):
        return item in self.names