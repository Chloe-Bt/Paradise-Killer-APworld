from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Beach"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


B_ID = count(300)
B_LOCATIONS = [
    LocationData(
        id=next(B_ID),
        name="Complete Horrified Ghost Quest",
        loc_type="quest",
        rule=Has("Vampire Report"),
    ),
    LocationData(
        id=next(B_ID),
        name="Activate Obelish Control Panel",
        loc_type="quest",
        rule=Has("Starlight Upgrade: Cosmos") & Has("Starlight Upgrade: Pyramids"),
    ),
    LocationData(
        id=next(B_ID),
        name="Island Sequence 019 Memento ",
        ingame_name="Collectable_Island019",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(B_ID),
        name="Radio Control Tower (Headlights on the Shore)",
        ingame_name="SoundTrack_HeadlightsOnTheShore",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(B_ID),
        name="Nubula Drink (Pillar Flower)",
        ingame_name="Collectable_Drink_Pillar",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(B_ID),
        name="Nebula Drink (Power of Goat Soda)",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(B_ID),
        name="Recording 005",
        ingame_name="Collectable_Transmission_005",
        loc_type="item",
        enabled_if=lambda options: options.enable_recordings,
    ),
    LocationData(
        id=next(B_ID),
        name="Quivering Jellyfish",
        ingame_name="Collectable_Jellyfish",
        loc_type="item",
    ),
    LocationData(
        id=next(B_ID),
        name="Playful Stones",
        ingame_name="Collectable_Stones",
        loc_type="item",
    ),
    LocationData(
        id=next(B_ID),
        name="Shinji (beach)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(B_ID),
        name="Shinji (up on the cliffs)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(B_ID),
        name="Carving (Lost Pain)",
        ingame_name="Collectable_ShrineCarving_LostPain",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(B_ID),
        name="Starlight Skin (Aspirational View)",
        ingame_name="StarlightSkin_06",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(B_ID),
        name="Starlight Skin (Ancient Text)",
        ingame_name="StarlightSkin_37",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(B_ID),
        name="Starlight Skin (Tropical Starlight)",
        ingame_name="StarlightSkin_07",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(B_ID),
        name="Starlight Skin (End of Day)",
        ingame_name="Update_StarlightSkin_001",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
        rule=Has("LLD Upgrade: Air Dash") & Has("LLD Upgrade: Double Jump"),
    ),
    LocationData(
        id=next(B_ID),
        name="Whisky Bottle (Code Whisky)",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]
B_ID_TO_NAME = {loc.id: loc.name for loc in B_LOCATIONS}
B_NAME_TO_ID = {loc.name: loc.id for loc in B_LOCATIONS}
