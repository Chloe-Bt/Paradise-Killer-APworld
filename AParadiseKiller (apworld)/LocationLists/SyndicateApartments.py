from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in SA_LOCATIONS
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
    region: str = "Syndicate Apartments"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Syndicate Apartments Locations
SA_LOCATIONS = [
    LocationData(
        id = 2401,
        name = "Syndicate Apartments: Nebula Drink (Parasol)",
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
        id = 2402,
        name = "Syndicate Apartments: Maddening Rare Plant",
        tags = {"Relic"},
    ),
    LocationData(
        id = 2403,
        name = "Syndicate Apartments: Aromatic Mushrooms",
        tags = {"Relic"},
    ),
    LocationData(
        id = 2404,
        name = "Syndicate Apartments: Ill-Fated Pleading Letter",
        tags = {"Relic"},
    ),
    LocationData(
        id = 2405,
        name = "Syndicate Apartments: Ultimate Tea",
        tags = {"Relic"},
    ),
    LocationData(
        id = 2406,
        name = "Syndicate Apartments: Well Loved Secateurs",
        tags = {"Relic"},
    ),
    LocationData(
        id = 2407,
        name = "Syndicate Apartments: Polite Luxury Chocolates",
        tags = {"Relic"},
    ),
    LocationData(
        id = 2408,
        name = "Syndicate Apartments: Starlight Skin (Dead Nebula)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
]

SA_ID_TO_NAME = {
    loc.id: loc.name
    for loc in SA_LOCATIONS
}

SA_NAME_TO_ID = {
    loc.name: loc.id
    for loc in SA_LOCATIONS
}