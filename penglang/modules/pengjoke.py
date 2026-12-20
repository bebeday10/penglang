from dataclasses import dataclass
from ..penglang import multitask
from asyncio import sleep
from rich import print
from random import choice

@dataclass
class PenguinJokeMachine:
    punchline_wait_seconds: int = 1

    def __post_init__(self):
        self.objects = [
            "chicken",
            "penguin",
            "spider",
            "dog",
            "cat",
            "horse",
            "alligator",
            "monkey",
            "cheetah",
            "atoms",
            "human",
            "grizzly bear",
            "employee",
            "octopus",
            "hat",
            "top hat",
            "head",
            "mozzarella cheese",
            "chihuahua",
            "investigator",
            "baker",
            "buffalo",
            "bison",
            "plant",
            "aloe vera",
            "cow",
            *list("1234567890"),
            "belt",
            "director",
            "producer",
            "knock-knock joke",
            "bell",
            "guy",
            "son",
            "tickle",
            "scientist",
            "joke",
            "mushroom",
            "bicycle",
            "corpse",
            "mountain",
            "book",
            "novel",
            "movie",
            "onomatopoeia",
            "gag",
            "cowculator",
            "calculator",
            "dinosaur",
            "Russian doll",
            "vest",
            "bee",
            "hair",
            "honeycomb",
            "bear",
            "gummy bear",
            "corkscrew",
            "actor",
            "week",
            "pneumonoultramicroscopicsilicovolcanoconiosis",
            "racehorse",
            "phone",
            "job",
            "road",
            "eye",
            "shirt",
            "clothes",
            "echo",
            "boxers",
            "company",
            "building",
            "computer",
            "shark",
            "clownfish",
            "apology",
            "dots",
            "dashes",
            "morse code",
            "typewriter",
            "painter",
            "paper",
            "drawing",
            "boxer",
            "graphics card",
            "processor",
            "fan",
            "wire",
            "mosaic",
            "video",
            "photo",
            "photographer",
            "fingernail",
            "PC",
            "message",
            "calendar",
            "paperclip"
        ]
        self.places = [
            "the road",
            "home",
            "the mall",
            "the city",
            "the Atlantic",
            "the other side",
            "the calendar factory",
            "the cafe",
            "college",
            "date night",
            "the cinema",
            "the moo-vies",
            "the studio",
            "game night",
            "the lab",
            "the graveyard",
            "the park",
            "the playground",
            "the mountains",
            "the library",
            "the cave",
            "the stable",
            "the rural land",
            "the farm",
            "the ice rink",
            "the beach",
            "the shore",
            "the company",
            "the computer",
            "the sea",
            "the typewriter",
            "the arena",
            "the hand",
            "the other hand",
            "the bag",
            "the PC case",
            "the phone",
            "the calendar"
            
        ]
    @multitask
    async def joke(self):
        print(self.get_start())
        await sleep(self.punchline_wait_seconds)
        print(self.get_end())

    def get_start(self):
        obj = choice(self.objects)
        second_obj = choice(self.objects)
        third_obj = choice(self.objects)
        place = choice(self.places)
        starts = [
            f"Why did the {obj} cross {place}?",
            f"Knock knock.",
            f"Why did the {obj} invest?",
            f"Why don't {second_obj} believe {obj}?",
            f"Why did the {obj} get fired from {place}?",
            f"How many {second_obj} does it take to make a {obj} laugh?",
            f"What did one {obj} say to the other?",
            f"What did the {obj} say when their {second_obj} left for {place}?",
            f"What do {obj} do on {place}?",
            f"What did {obj} say to {second_obj}?",
            f"Did you hear about the {obj} who invented the {second_obj}?",
            f"How do you count {obj}?",
            f"I hate {obj}—",
            f"What do you call a {obj} in a {second_obj}?",
            f"Why do {obj} have sticky {second_obj}?",
            f"What do you call a {obj} with no {second_obj}?",
            f"What did the {obj} say when {second_obj} ate the {third_obj}?",
            f"What do you call a {obj} written in {second_obj} and {third_obj}?"
        ]
        return choice(starts)

    def get_end(self):
        obj = choice(self.objects)
        second_obj = choice(self.objects)
        place = choice(self.places)
        ends = [
            f"Because {obj} wanted to get to {place}.",
            f"{obj}'s here.",
            f"Because {second_obj} was a {obj} at {place}.",
            f"Because {obj} make up everything.",
            f"{obj} took a day off.",
            f"Ten-{obj}.",
            f"You wait here. I'll go on a {obj}.",
            f"{obj}.",
            f"The {obj} told {second_obj} to.",
            f"Go to {place}.",
            f"Nice {obj}.",
            f"{second_obj} won the no-{obj} prize.",
            f"With a {obj}.",
            f"{obj}'s so full of {second_obj}.",
            f"A {obj}.",
            f"Because {obj} use {second_obj}.",
            f"{obj} tastes a little funny.",
            f"Re-{obj}."
        ]
        return choice(ends)
