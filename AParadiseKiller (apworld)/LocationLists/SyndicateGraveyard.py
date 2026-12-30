from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Syndicate Graveyard"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


SG_ID = count(2500)
SG_LOCATIONS = [
    LocationData(
        id=next(SG_ID),
        name="Eyes Kiwami Blood Sample",
        ingame_name="SealThird_KiwamiBloodSample",
        loc_type="item",
        rule=Has("Starlight Upgrade: Worship") & Has("Starlight Upgrade: Pyramids"),
    ),
    LocationData(
        id=next(SG_ID),
        name="Grace Bloodlines' Blood Vial",
        ingame_name="GraceBloodlines_GraveNote",
        loc_type="item",
        rule=Has("Starlight Upgrade: Cosmos"),
    ),
    LocationData(
        id=next(SG_ID),
        name="Nebula Drink (The Elusive Chocolate)",
        ingame_name="Collectable_Drink_ElusiveChocolate_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(SG_ID),
        name="Vintage Watch",
        ingame_name="Collectable_OLK_Watch",
        loc_type="item",
    ),
    LocationData(
        id=next(SG_ID),
        name="Shinji (behind some plants)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(SG_ID),
        name="Starlight Skin (Symbols of Secrets)",
        ingame_name="StarlightSkin_25",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
]

SG_ID_TO_NAME = {loc.id: loc.name for loc in SG_LOCATIONS}
SG_NAME_TO_ID = {loc.name: loc.id for loc in SG_LOCATIONS}
