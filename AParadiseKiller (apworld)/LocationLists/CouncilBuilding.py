from dataclasses import dataclass, field
from itertools import count
from typing import Callable

from rule_builder.rules import Has, Rule, CanReachRegion
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Council Building"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


CB_ID = count(600)
CB_LOCATIONS = [
    LocationData(
        id=next(CB_ID),
        name="Island Sequence 003 Memento",
        ingame_name="Collectable_Island003",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CB_ID),
        name="Customised Space Helmet",
        ingame_name="LD_space_helmet",
        loc_type="item",
    ),
    LocationData(
        id=next(CB_ID),
        name="Radio Control Tower (To The Heart)",
        ingame_name="SoundTrack_ToTheHeart",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(CB_ID),
        name="Grotesque Pyramid Charms",
        ingame_name="Collectable_PyramidCharm",
        loc_type="item",
    ),
    LocationData(
        id=next(CB_ID),
        name="Haunting Sculpture",
        ingame_name="Collectable_Sculpture",
        loc_type="item",
    ),
    LocationData(
        id=next(CB_ID),
        name="Nauseating Offering Gems",
        ingame_name="Collectable_OfferingGems",
        loc_type="item",
    ),
    LocationData(
        id=next(CB_ID),
        name="Shinji (Lobby)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CB_ID),
        name="Shinji (Walkway to gate)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CB_ID),
        name="Shinji (Roof)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CB_ID),
        name="Carving (Exclusive Silent Goat)",
        ingame_name="Collectable_SilentTowerCarving",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(CB_ID),
        name="Starlight Skin (Forbidden City)",
        ingame_name="StarlightSkin_12",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CB_ID),
        name="Starlight Skin (Blazing Sunset)",
        ingame_name="StarlightSkin_13",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CB_ID),
        name="Starlight Skin (Symbols of an Architect)",
        ingame_name="StarlightSkin_24",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CB_ID),
        name="Starlight Skin (Silent Watchers')",
        ingame_name="Update_StarlightSkin_005",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CB_ID),
        name="Whiskey Bottle (Grinning Helper Whisky)",
        ingame_name="Whisky_011",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]

CB_ID_TO_NAME = {loc.id: loc.name for loc in CB_LOCATIONS}
CB_NAME_TO_ID = {loc.name: loc.id for loc in CB_LOCATIONS}
