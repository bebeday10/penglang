from dataclasses import dataclass

from rich.console import RenderableType, Console
from rich.table import Table


@dataclass
class PenguinFlatItemIce:
    flat_item_ice: Table | None = None
    def __post_init__(self):
        if self.flat_item_ice is None:
            self.flat_item_ice = Table()

    def add_item_rows(self, *items: RenderableType):
        self.flat_item_ice.add_row(*items)

    def add_item_groups(self, *group_names: RenderableType):
        for group_name in group_names:
            self.flat_item_ice.add_column(group_name)
        
    def show(self):
        Console().print(self.flat_item_ice)

    def __getattr__(self, item):
        return getattr(self.flat_item_ice, item)


        