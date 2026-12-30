from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Pyramid"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


P_ID = count(2000)
P_LOCATIONS = [
    LocationData(
        id=next(P_ID),
        name="Shinji (on top of Pyramid)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
]

P_ID_TO_NAME = {loc.id: loc.name for loc in P_LOCATIONS}
P_NAME_TO_ID = {loc.name: loc.id for loc in P_LOCATIONS}
