#Syndicate HQ
SHQ_ID_TO_NAME = {}
ALL_SHQ = list(SHQ_ID_TO_NAME.keys())

from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in SHQ_LOCATIONS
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
    region: str = "Syndicate HQ"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Syndicate HQ Locations
SHQ_LOCATIONS = [
    LocationData(
        id = 2601,
        name = "Syndicate HQ: Island Sequence Momento 001",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 2602,
        name = "Syndicate HQ: Island Sequence Momento 002",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 2603,
        name = "Syndicate HQ: red crest 1/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2604,
        name = "Syndicate HQ: red crest 2/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2605,
        name = "Syndicate HQ: red crest 3/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2606,
        name = "Syndicate HQ: red crest 4/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2607,
        name = "Syndicate HQ: red crest 5/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2608,
        name = "Syndicate HQ: red crest 6/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2609,
        name = "Syndicate HQ: red crest 7/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2610,
        name = "Syndicate HQ: red crest 8/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2611,
        name = "Syndicate HQ: red crest 9/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2612,
        name = "Syndicate HQ: red crest 10/10",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2613,
        name = "Syndicate HQ: blue crest",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 2614,
        name = "Syndicate HQ: Radio Control Tower (Leaving)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 2615,
        name = "Syndicate HQ: Radio Control Tower (End of the World)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 2616,
        name = "Syndicate HQ: Nebula Drink (Angel Ward)",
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
        id = 2617,
        name = "Syndicate HQ: Shinji (Along the eastern face)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 2618,
        name = "Syndicate HQ: Shinji (Along the eastern face)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 2619,
        name = "Syndicate HQ: Shinji (plaza)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 2620,
        name = "Syndicate HQ: Carving (Damned Harmony)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 2621,
        name = "Syndicate HQ: Starlight Skin (Symbols of Day Break)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 2622,
        name = "Syndicate HQ: Starlight Skin (Idol Starlight)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 2623,
        name = "Syndicate HQ: Starlight Skin (Bear the Shiba)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
]

SHQ_ID_TO_NAME = {
    loc.id: loc.name
    for loc in SHQ_LOCATIONS
}

SHQ_NAME_TO_ID = {
    loc.name: loc.id
    for loc in SHQ_LOCATIONS
}