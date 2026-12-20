from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in T_LOCATIONS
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
    region: str = "Tunnel"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Tunnel Locations
T_LOCATIONS = [
    LocationData(
        id = 2701,
        name = "Tunnel: Island Sequence Momento 012",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 2702,
        name = "Tunnel: Despairing Diary",
        tags = {"Relic"},
    ),
    LocationData(
        id = 2703,
        name = "Tunnel: Shinji",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 2704,
        name = "Tunnel: Carving (Cosmic Deceit)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
]

T_ID_TO_NAME = {
    loc.id: loc.name
    for loc in T_LOCATIONS
}

T_NAME_TO_ID = {
    loc.name: loc.id
    for loc in T_LOCATIONS
}