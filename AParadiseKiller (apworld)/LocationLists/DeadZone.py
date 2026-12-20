from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in DZ_LOCATIONS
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
    region: str = "Dead Zone"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Dead Zone Locations
DZ_LOCATIONS = [
    LocationData(
        id = 901,
        name = "Dead Zone: Island Sequence Momento 016",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 902,
        name = "Dead Zone: Island Sequence Momento 017",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 903,
        name = "Dead Zone: Nebula Drink (Blood Fountain)",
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
        id = 904,
        name = "Dead Zone: Shinji",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 905,
        name = "Dead Zone: Carving (Dying from Sadness)",
        enabled_if = lambda options: options.enable_shrines,
        rule = lambda state, options, player: state.has("Blue Crest", player),
        tags = {"Carving"},
    ),
    LocationData(
        id = 906,
        name = "Dead Zone: Whisky Bottle (Winning Devil Whisky)",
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

DZ_ID_TO_NAME = {
    loc.id: loc.name
    for loc in DZ_LOCATIONS
}

DZ_NAME_TO_ID = {
    loc.name: loc.id
    for loc in DZ_LOCATIONS
}