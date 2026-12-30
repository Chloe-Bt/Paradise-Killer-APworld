from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Secret Bunker"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


SB_ID = count(2300)
SB_LOCATIONS = [
    LocationData(
        id=next(SB_ID),
        name="Corridor Key",
        ingame_name="corridor_key",
        loc_type="item",
    ),
    LocationData(
        id=next(SB_ID),
        name="Dainonigate's Blood Sample",
        ingame_name="SealThird_DainonigateBloodSample",
        loc_type="item",
    ),
]

SB_ID_TO_NAME = {loc.id: loc.name for loc in SB_LOCATIONS}
SB_NAME_TO_ID = {loc.name: loc.id for loc in SB_LOCATIONS}
