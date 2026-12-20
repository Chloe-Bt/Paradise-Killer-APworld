from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in B_LOCATIONS
        if loc.enabled_if <= enabled_settings
    ]

def get_location_ids(enabled_settings: set[str]):
    return [
        loc.id
        for loc in get_enabled_locations(enabled_settings)
    ]



@dataclass(frozen=True)
class LocationData:
    id: int
    name: str

    # Optional metadata
    region: str = "Beach"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Beach Locations
B_LOCATIONS = [
    LocationData(
        id = 301,
        name = "Beach: Complete Ghost Quest (Horrified Ghost)",
        rule = lambda state, options, player: (
            state.has("Vampire Report", player)
        ),
        tags = {"Quest"},
    ),
    LocationData(
        id = 304,
        name = "Beach: Activate Obelish Control Panel",
        rule = lambda state, options, player: (
            state.has("Starlight Upgrade: Cosmos", player)
            and state.has("Starlight Upgrade: Pyramids", player)
        ),
        tags = {"Quest"},
    ),
    LocationData(
        id = 305,
        name = "Beach: Island Sequence Momento 019",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 306,
        name = "Beach: Radio Control Tower (Headlights on the Shore)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 307,
        name="Beach: Nubula Drink (Pillar Flower)",
        enabled_if = lambda options: (
            options.enable_nebula_drinks
            or options.goal == "lady_soda_dies"
        ),
        rule = lambda state, options, player: (
            not options.enable_soda_license
            or state.has("Soda License (unlock ability to buy soda cans)", player)
        ),
        tags = {"Nebula Drink"},
    ),
    LocationData(
        id = 308,
        name="Beach: Nebula Drink (Power of Goat Soda)",
        enabled_if = lambda options: (
            options.enable_nebula_drinks
            or options.goal == "lady_soda_dies"
        ),
        rule = lambda state, options, player: (
            not options.enable_soda_license
            or state.has("Soda License (unlock ability to buy soda cans)", player)
        ),
        tags = {"Nebula Drink"},
    ),
    LocationData(
        id = 309,
        name="Beach: Recording 005",
        enabled_if = lambda options: options.enable_recordings,
        tags = {"Recording"},
    ),
    LocationData(
        id = 310,
        name="Beach: Quivering Jellyfish",
        tags = {"Relic"},
    ),
    LocationData(
        id = 311,
        name="Beach: Playful Stones",
        tags = {"Relic"},
    ),
    LocationData(
        id = 312,
        name="Beach: Shinji (beach)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 313,
        name="Beach: Shinji (up on the cliffs)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 314,
        name="Beach: Carving (Lost Pain)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 315,
        name="Beach: Starlight Skin (Aspirational View)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 316,
        name="Beach: Starlight Skin (Ancient Text)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 317,
        name="Beach: Starlight Skin (Tropical Starlight)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 318,
        name="Beach: Starlight Skin (End of Day)",
        enabled_if = lambda options: options.enable_starlight_skins,
        rule = lambda state, options, player: (
            state.has("LLD Upgrade: Air Dash", player)
            or state.has("LLD Upgrade: Double Jump", player)
        ),
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 319,
        name="Beach: Whisky Bottle (Code Whisky)",
        enabled_if = lambda options: (
            options.enable_whisky_bottles
            or options.goal == "lady_whisky_dies"
        ),
        rule = lambda state, options, player: (
            not options.enable_alcohol_license
            or state.has("Alcohol License (unlock ability to get whisky bottles)", player)
        ),
        tags = {"Whisky Bottle"},
    ),
]
B_ID_TO_NAME = {
    loc.id: loc.name
    for loc in B_LOCATIONS
}

B_NAME_TO_ID = {
    loc.name: loc.id
    for loc in B_LOCATIONS
}