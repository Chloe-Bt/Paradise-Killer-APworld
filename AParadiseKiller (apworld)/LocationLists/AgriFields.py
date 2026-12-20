from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in AF_LOCATIONS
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
    region: str = "Agri Fields"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)




# Agri Fields Locations
AF_LOCATIONS = [
    #Island Momentos
    LocationData(
        id = 201,
        name="Agri Fields: Island Sequence Momento 010",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),

    # Key Items
    LocationData(
        id = 202,
        name="Agri Fields: Protest Letter",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 203,
        name="Agri Fields: Valve Handle 1",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 204,
        name="Agri Fields: Valve Handle 2",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 205,
        name="Agri Fields: Valve Handle 3",
        tags = {"Key Item"},
    ),

    # Radio Control Tower
    LocationData(
        id = 206,
        name="Agri Fields: Radio Control Tower (Go! Go! Style)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),

    # Nebula Drink
    LocationData(
        id = 207,
        name="Agri Fields: Nebula Drink (Bizarre Lychee)",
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

    #Recording
    LocationData(
        id = 210,
        name="Agri Fields: Recording 004",
        enabled_if = lambda options: options.enable_recordings,
        tags = {"Recording"},
    ),

    #Whisky Bottle
    LocationData(
        id = 218,
        name="Agri Fields: Whisky Bottle (Seven Spies Whisky)",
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

    # Quests
    LocationData(
        id = 208,
        name="Agri Fields: Watering the Agri Fields",
        rule = lambda state, options, player: state.has("Valve Handle", player, 3),
        tags = {"Quest"},
    ),
    LocationData(
        id = 209,
        name="Agri Fields: Activate the Comms Tower",
        rule = lambda state, options, player: (
            state.has("Starlight Upgrade: Goat", player)
            and state.has("Starlight Upgrade: Cosmos", player)
        ),
        tags = {"Quest"},
    ),
    
    # Relics
    LocationData(
        id = 211,
        name="Agri Fields: Covetable Workers Reward",
        tags = {"Relic"},
    ),

    LocationData(
        id = 212,
        name="Agri Fields: Proud Pin Badge",
        tags = {"Relic"},
    ),

    # Shinji
    LocationData(
        id = 213,
        name="Agri Fields: Shinji (crop patch)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 214,
        name="Agri Fields: Shinji (comms tower)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    
    # Starlight Skins
    LocationData(
        id = 215,
        name="Agri Fields: Starlight Skin (Loquacious Jellyfish)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 216,
        name="Agri Fields: Starlight Skin (Fortified Desert)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 217,
        name="Agri Fields: Starlight Skin (Wonderful Skyline)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
]

AF_ID_TO_NAME = {
    loc.id: loc.name
    for loc in AF_LOCATIONS
}

AF_NAME_TO_ID = {
    loc.name: loc.id
    for loc in AF_LOCATIONS
}