from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in CH_LOCATIONS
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
    region: str = "Citizen Housing"
    enabled_if: Callable | None = None
    rule: Callable | None = None
    tags: set[str] = field(default_factory=set)



# Citizen Housing Locations
CH_LOCATIONS = [
    LocationData(
        id = 501,
        name = "Citizen Housing: Island Sequence Momento 005",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 502,
        name = "Citizen Housing: Island Sequence Momento 006",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 503,
        name = "Citizen Housing: Island Sequence Momento 015",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 504,
        name = "Citizen Housing: Island Sequence Momento 018",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 505,
        name = "Citizen Housing: Island Sequence Momento 022",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 506,
        name = "Citizen Housing: Island Sequence Momento 023",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 507,
        name = "Citizen Housing: Island Sequence Momento 024",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 508,
        name = "Citizen Housing: Blue Crest (Behind Convenience Store)",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 509,
        name = "Citizen Housing: Blue Crest (In River)",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 510,
        name = "Citizen Housing: Dog Treats",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 511,
        name = "Citizen Housing: Creased Employee Card",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 512,
        name = "Citizen Housing: Pile Bunker Gauntlets",
        rule = lambda state, options, player: (
            state.has("Starlight Upgrade: Worship", player)
            and state.has("Starlight Upgrade: Pyramids", player)
        ),
        tags = {"Key Item"},
    ),
    LocationData(
        id = 515,
        name = "Citizen Housing: Radio Control Tower (8th Street Rose)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 516,
        name = "Citizen Housing: Radio Control Tower (House of Bliss)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 517,
        name = "Citizen Housing: Nebula Drink (Sanitea)",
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
        id = 518,
        name = "Citizen Housing: Nebula Drink (Crystal Sparkling Water)",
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
        id = 519,
        name = "Citizen Housing: Nebula Drink (O.O.O.)",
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
        id = 520,
        name = "Citizen Housing: Give Dog Treats to Bear",
        rule = lambda state, options, player: state.has("Dog Treats", player),
        tags = {"Quest"},
    ),
    LocationData(
        id = 521,
        name = "Citizen Housing: Inaccurate Alarm Clock",
        tags = {"Relic"},
    ),
    LocationData(
        id = 522,
        name = "Citizen Housing: Coveted Loyalty Card",
        tags = {"Relic"},
    ),
    LocationData(
        id =523 ,
        name = "Citizen Housing: Obsequious Love Letter",
        tags = {"Relic"},
    ),
    LocationData(
        id = 524,
        name = "Citizen Housing: Duplicated Rotten Eggs",
        tags = {"Relic"},
    ),
    LocationData(
        id =525 ,
        name = "Citizen Housing: Fashionable Dead Nebula Phone Charm",
        tags = {"Relic"},
    ),
    LocationData(
        id = 526,
        name = "Citizen Housing: Idiotic Loyalty Levels",
        tags = {"Relic"},
    ),
    LocationData(
        id = 527,
        name = "Citizen Housing: Wretched CD",
        tags = {"Relic"},
    ),
    LocationData(
        id = 528,
        name = "Citizen Housing: Unavoidable Pain Pills",
        tags = {"Relic"},
    ),
    LocationData(
        id = 529,
        name = "Citizen Housing: Glittering Sequin Ward",
        tags = {"Relic"},
    ),
    LocationData(
        id = 530,
        name = "Citizen Housing: Shameful Fake Golden Crown",
        tags = {"Relic"},
    ),
    LocationData(
        id = 531,
        name = "Citizen Housing: Shinji (river behind park)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 532,
        name = "Citizen Housing: Shinji (two-storey apartment leading to Mountain Gorge)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 533,
        name = "Citizen Housing: Shinji (ladders atop deep factory)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 534,
        name = "Citizen Housing: Shinji (Atop a house oposite of Dead Zone)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 535,
        name = "Citizen Housing: Shinji (Leading to Dead Zone)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 538,
        name = "Citizen Housing: Carving (Endless Moon)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 539,
        name = "Citizen Housing: Carving (Nightmare Revival)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 540,
        name = "Citizen Housing: Starlight Skin (Blissful Sky)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 541,
        name = "Citizen Housing: Starlight Skin (Vibing)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 542,
        name = "Citizen Housing: Starlight Skin (Mysterious Carp)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 543,
        name = "Citizen Housing: Starlight Skin (Hallowed Bamboo)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 544,
        name = "Citizen Housing: Starlight Skin (Escape to the City)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 545,
        name = "Citizen Housing: Starlight Skin (The Day Breaks)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 546,
        name = "Citizen Housing: Whisky Bottle (An Answer Lost Whisky)",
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
    LocationData(
        id = 547,
        name = "Citizen Housing: Whisky Bottle (Chaos Domain Whisky)",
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
    LocationData(
        id = 548,
        name = "Citizen Housing: Whisky Bottle (A Gothic Second Whisky)",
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

CH_ID_TO_NAME = {
    loc.id: loc.name
    for loc in CH_LOCATIONS
}

CH_NAME_TO_ID = {
    loc.name: loc.id
    for loc in CH_LOCATIONS
}