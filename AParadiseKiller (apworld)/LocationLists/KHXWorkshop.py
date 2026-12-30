from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "K. HX's Workshop"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


KHX_ID = count(1400)
KHX_LOCATIONS = [
    LocationData(
        id=next(KHX_ID),
        name="Radio Control Tower (About That...)",
        ingame_name="SoundTrack_AboutThat",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(KHX_ID),
        name="K. HX's Workshop: Nebula Drink (Angel Nebula)",
        ingame_name="Collectable_Drink_AngelNebula",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(KHX_ID),
        name="K. HX's Workshop: Starlight Skin (Symbols of Medication)",
        ingame_name="StarlightSkin_27",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(KHX_ID),
        name="K. HX's Workshop: Whisky Bottle (No Warning Whisky)",
        ingame_name="Whisky_008",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]

KHX_ID_TO_NAME = {loc.id: loc.name for loc in KHX_LOCATIONS}
KHX_NAME_TO_ID = {loc.name: loc.id for loc in KHX_LOCATIONS}
