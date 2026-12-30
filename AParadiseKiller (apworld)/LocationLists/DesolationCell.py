from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Desolation Cell"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


DC_ID = count(1100)
DC_LOCATIONS = [
    LocationData(
        id=next(DC_ID),
        name="Henry's Safe Key",
        ingame_name="HenryPossession_SafeKeyItem",
        loc_type="item",
    ),
    LocationData(
        id=next(DC_ID),
        name="Chivalrous War",
        ingame_name="Collectable_Akiko_relic",
        loc_type="item",
    ),
    LocationData(
        id=next(DC_ID),
        name="Starlight Skin (Bridge to Nowhere)",
        ingame_name="StarlightSkin_18",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
]

DC_ID_TO_NAME = {loc.id: loc.name for loc in DC_LOCATIONS}
DC_NAME_TO_ID = {loc.name: loc.id for loc in DC_LOCATIONS}
