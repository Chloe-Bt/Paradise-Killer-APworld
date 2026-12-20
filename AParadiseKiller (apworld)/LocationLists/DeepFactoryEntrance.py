from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in DFE_LOCATIONS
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
    region: str = "Deep Factory Entrance"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)


# Deep Factory Entrance Locations
DFE_LOCATIONS = [
    LocationData(
        id = 1001,
        name = "Deep Factory Entrance: Island Sequence Momento 007",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 1002,
        name = "Deep Factory Entrance: Island Sequence Momento 008",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 1003,
        name = "Deep Factory Entrance: Island Sequence Momento 009",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 1004,
        name = "Deep Factory Entrance: Space Helmet",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 1005,
        name = "Deep Factory Entrance: Crane System Unlock Card",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 1006,
        name = "Deep Factory Entrance: Recording 003",
        enabled_if = lambda options: options.enable_recordings,
        tags = {"Recording"},
    ),
    LocationData(
        id = 1007,
        name="Deep Factory Entrance: Shinji (east warehouse)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 1008,
        name="Deep Factory Entrance: Shinji (shore west of warehouse)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 1009,
        name="Deep Factory Entrance: Shinji (grassy cliffs)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 1010,
        name="Deep Factory Entrance: Carving (Blood Dancer)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 1011,
        name="Deep Factory Entrance: Carving (Dire Rose)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 1012,
        name="Deep Factory Entrance: Starlight Skin (Idyllic Beach)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 1013,
        name="Deep Factory Entrance: Starlight Skin (Terrifying Shallows)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
]
'''
    LocationData(
        id = 1014,
        name = "Deep Factory Entrance: Starlight Upgrade (Worship)",
        enabled_if = lambda options: (
            (options.enable_nebula_drinks
            or options.goal.value == options.goal.option_lady_soda_dies)
            and options.number_nebula_drinks.value >= 10
        ),
        rule = lambda state, options, player: (
            state.count_group_unique("Nebula Soda Drinks", player) >= 10
        ),
        tags = {"Starlight Upgrade"},
    ),
'''

DFE_ID_TO_NAME = {
    loc.id: loc.name
    for loc in DFE_LOCATIONS
}

DFE_NAME_TO_ID = {
    loc.name: loc.id
    for loc in DFE_LOCATIONS
}