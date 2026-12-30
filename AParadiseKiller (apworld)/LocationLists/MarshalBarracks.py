from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule, CanReachRegion
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Marshal Barracks"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


MB_ID = count(1500)
MB_LOCATIONS = [
    LocationData(
        id=next(MB_ID),
        name="Carving (New Night)",
        ingame_name="Collectable_ShrineCarving_NewNight",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
        rule=(
            Has("Starlight Upgrade: Cosmos")
            & Has("Starlight Upgrade: Pyramids")
            & CanReachRegion("Dead Zone")
        ),
    ),
]

MB_ID_TO_NAME = {loc.id: loc.name for loc in MB_LOCATIONS}
MB_NAME_TO_ID = {loc.name: loc.id for loc in MB_LOCATIONS}
