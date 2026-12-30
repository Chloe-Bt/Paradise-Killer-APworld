from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Mountain Gorge"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


MG_ID = count(1600)
MG_LOCATIONS = [
    LocationData(
        id=next(MG_ID),
        name="Island Sequence Memento 013",
        ingame_name="Collectable_Island013",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(MG_ID),
        name="Island Sequence Memento 021",
        ingame_name="Collectable_Island021",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(MG_ID),
        name="Radio Control Tower (Midori Eyes)",
        ingame_name="SoundTrack_MidoriEyes",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(MG_ID),
        name="Nebula Drink (Dead Moon)",
        ingame_name="Collectable_Drink_DeadMoon_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(MG_ID),
        name="Recording 001",
        ingame_name="Collectable_Transmission_001",
        loc_type="item",
        enabled_if=lambda options: options.enable_recordings,
    ),
    LocationData(
        id=next(MG_ID),
        name="Recording 002",
        ingame_name="Collectable_Transmission_002",
        loc_type="item",
        enabled_if=lambda options: options.enable_recordings,
    ),
    LocationData(
        id=next(MG_ID),
        name="Shinji (large Silent Goat statue)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(MG_ID),
        name="Shinji (Below Foot Bath)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(MG_ID),
        name="Shinji (lower foundations)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(MG_ID),
        name="Shinji (rocky cliffs overlooking path)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(MG_ID),
        name="Whisky Bottle (Dead Man's Ambition Whisky)",
        ingame_name="Whisky_002",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]

MG_ID_TO_NAME = {loc.id: loc.name for loc in MG_LOCATIONS}
MG_NAME_TO_ID = {loc.name: loc.id for loc in MG_LOCATIONS}
