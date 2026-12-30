from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Doom Jazz's Yacht"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


DJY_ID = count(1200)
DJY_LOCATIONS = [
    LocationData(
        id=next(DJY_ID),
        name="Vampire Report",
        ingame_name="Ghost_Vampire_Item",
        loc_type="item",
    ),
]

DJY_ID_TO_NAME = {loc.id: loc.name for loc in DJY_LOCATIONS}
DJY_NAME_TO_ID = {loc.name: loc.id for loc in DJY_LOCATIONS}
