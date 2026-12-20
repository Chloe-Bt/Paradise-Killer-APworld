from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in MG_LOCATIONS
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
    region: str = "Mountain Gorge"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Mountain Gorge Locations
MG_LOCATIONS = [
    LocationData(
        id = 1601,
        name = "Mountain Gorge: Island Sequence Momento 013",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 1602,
        name = "Mountain Gorge: Island Sequence Momento 021",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 1603,
        name = "Mountain Gorge: Radio Control Tower (Midori Eyes)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 1604,
        name = "Mountain Gorge: Nebula Drink (Dead Moon)",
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
        id = 1605,
        name = "Mountain Gorge: Recording 001",
        enabled_if = lambda options: options.enable_recordings,
        tags = {"Recording"},
    ),
    LocationData(
        id = 1606,
        name = "Mountain Gorge: Recording 002",
        enabled_if = lambda options: options.enable_recordings,
        tags = {"Recording"},
    ),
    LocationData(
        id = 1607,
        name = "Mountain Gorge: Shinji (large Silent Goat statue)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 1608,
        name = "Mountain Gorge: Shinji (Below Foot Bath)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 1609,
        name = "Mountain Gorge: Shinji (lower foundations)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 1610,
        name = "Mountain Gorge: Shinji (rocky cliffs overlooking path)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 1611,
        name = "Mountain Gorge: Whisky Bottle (Dead Man's Ambitious Whisky)",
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

MG_ID_TO_NAME = {
    loc.id: loc.name
    for loc in MG_LOCATIONS
}

MG_NAME_TO_ID = {
    loc.name: loc.id
    for loc in MG_LOCATIONS
}