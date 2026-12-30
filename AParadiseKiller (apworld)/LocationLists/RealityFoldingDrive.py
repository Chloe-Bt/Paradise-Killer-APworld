from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Reality Folding Drive"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


RFD_ID = count(2100)
RFD_LOCATIONS = [
    LocationData(
        id=next(RFD_ID),
        name="Complete Wayward Ghost Quest",
        loc_type="quest",
        rule=Has("Creased Employee Card"),
    ),
    LocationData(
        id=next(RFD_ID),
        name="Island Sequence 011 Memento",
        ingame_name="Collectable_Island011",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(RFD_ID),
        name="Lyrics",
        ingame_name="LydiaAndSamMotive_SongLyrics",
        loc_type="item",
    ),
    LocationData(
        id=next(RFD_ID),
        name="Nebula Drink (Provocative Flower)",
        ingame_name="Collectable_Drink_Provocative",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(RFD_ID),
        name="Deader Nebula",
        ingame_name="Collectable_Drink_DeaderNebula",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(RFD_ID),
        name="Shinji (Under concrete bridge)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(RFD_ID),
        name="Shinji (on roof RFD)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule & Has("LLD Upgrade: Double Jump"),
    ),
    LocationData(
        id=next(RFD_ID),
        name="Starlight Skin (Symbols of the Witness)",
        ingame_name="StarlightSkin_33",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(RFD_ID),
        name="Starlight Skin (Symbol of a Bar Master)",
        ingame_name="StarlightSkin_32",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(RFD_ID),
        name="Starlight Skin (Transmission Tower)",
        ingame_name="Update_StarlightSkin_003",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(RFD_ID),
        name="Starlight Upgrade (Pyramids)",
        ingame_name="SymbolSDCard_Pyramids",
        loc_type="item",
        rule=Has("Locker Code"),
    ),
    LocationData(
        id=next(RFD_ID),
        name="Whisky Bottle (Mikami's Masterpiece 4 Whisky)",
        ingame_name="Whisky_006",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]

RFD_ID_TO_NAME = {loc.id: loc.name for loc in RFD_LOCATIONS}
RFD_NAME_TO_ID = {loc.name: loc.id for loc in RFD_LOCATIONS}
