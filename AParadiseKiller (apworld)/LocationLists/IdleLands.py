from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Idle Lands"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


IL_ID = count(100)
IL_LOCATIONS = [
    LocationData(
        id=next(IL_ID),
        name="Shinji (bedroom)",
        loc_type="shinji",
    ),
    LocationData(
        id=next(IL_ID),
        name="Wistful Photo",
        ingame_name="Collectable_LDPhoto",
        loc_type="item",
    ),
    LocationData(
        id=next(IL_ID),
        name="Dulled Perculator",
        ingame_name="Collectable_Percolator",
        loc_type="item",
    ),
    LocationData(
        id=next(IL_ID),
        name="Well-read Book",
        ingame_name="Collectable_wellreadbook",
        loc_type="item",
    ),
    LocationData(
        id=next(IL_ID),
        name="Starlight Upgrade (Goat)",
        ingame_name="starlight",
        loc_type="item",
    ),
]

IL_ID_TO_NAME = {loc.id: loc.name for loc in IL_LOCATIONS}
IL_NAME_TO_ID = {loc.name: loc.id for loc in IL_LOCATIONS}
