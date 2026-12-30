from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Agri Fields"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


AF_ID = count(200)
AF_LOCATIONS = [
    # Island Mementos
    LocationData(
        id=next(AF_ID),
        name="Island Sequence 010 Memento",
        ingame_name="Collectable_Island010",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    # Key Items
    LocationData(
        id=next(AF_ID),
        name="Protest Letter",
        ingame_name="Ghost_Protests_Item",
        loc_type="item",
    ),
    LocationData(
        id=next(AF_ID),
        name="Valve Handle 1",
        ingame_name="Switch_FarmWaterfallValve_01",
        loc_type="crest",
    ),
    LocationData(
        id=next(AF_ID),
        name="Valve Handle 2",
        ingame_name="Switch_FarmWaterfallValve_02",
        loc_type="crest",
    ),
    LocationData(
        id=next(AF_ID),
        name="Valve Handle 3",
        ingame_name="Switch_FarmWaterfallValve_03",
        loc_type="crest",
    ),
    # Radio Control Tower
    LocationData(
        id=next(AF_ID),
        name="Radio Control Tower (Go! Go! Style)",
        ingame_name="NewGhost_GoGoStyle",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    # Nebula Drink
    LocationData(
        id=next(AF_ID),
        name="Nebula Drink (Bizarre Lychee)",
        ingame_name="Collectable_Drink_BizzareLychee_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    # Recording
    LocationData(
        id=next(AF_ID),
        name="Recording 004",
        ingame_name="Collectable_Transmission_004",
        loc_type="item",
        enabled_if=lambda options: options.enable_recordings,
    ),
    # Whisky Bottle
    LocationData(
        id=next(AF_ID),
        name="Whisky Bottle (Seven Spies Whisky)",
        ingame_name="Whisky_007",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
    # Quests
    LocationData(
        id=next(AF_ID),
        name="Watering the Agri Fields",
        loc_type="quest",
        rule=Has("Valve Handle", 3),
    ),
    LocationData(
        id=next(AF_ID),
        name="Activate the Comms Tower",
        loc_type="quest",
        rule=Has("Starlight Upgrade: Goat") & Has("Starlight Upgrade: Cosmos"),
    ),
    # Relics
    LocationData(
        id=next(AF_ID),
        name="Covetable Workers Reward",
        loc_type="item",
        ingame_name="Collectable_Footbath",
    ),
    LocationData(
        id=next(AF_ID),
        name="Proud Pin Badge",
        ingame_name="Collectable_PinBadge",
        loc_type="item",
    ),
    # Shinji
    LocationData(
        id=next(AF_ID),
        name="Shinji (crop patch)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(AF_ID),
        name="Shinji (comms tower)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    # Starlight Skins
    LocationData(
        id=next(AF_ID),
        name="Starlight Skin (Loquacious Jellyfish)",
        ingame_name="StarlightSkin_21",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(AF_ID),
        name="Starlight Skin (Forfeited Desert)",
        ingame_name="Update_StarlightSkin_004",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(AF_ID),
        name="Starlight Skin (Wonderful Skyline)",
        ingame_name="StarlightSkin_10",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
]

AF_ID_TO_NAME = {loc.id: loc.name for loc in AF_LOCATIONS}
AF_NAME_TO_ID = {loc.name: loc.id for loc in AF_LOCATIONS}
