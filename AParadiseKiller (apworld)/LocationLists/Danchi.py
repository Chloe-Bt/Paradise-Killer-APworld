from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in D_LOCATIONS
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
    region: str = "Danchi"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Danchi Locations
D_LOCATIONS = [
    LocationData(
        id = 801,
        name = "Danchi: Finish Ghost Quest - Grieving Ghost",
        rule = lambda state, options, player: state.has("Severed Arm", player),
        tags = {"Quest"},
    ),
    LocationData(
        id = 802,
        name = "Danchi: Severed Hand",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 803,
        name = "Danchi: Severed Arm",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 804,
        name = "Danchi: Yellow Crest (Danchi tower)",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 805,
        name = "Danchi: Yellow Crest (walkway)",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 806,
        name = "Danchi: Radio Control Tower (The Lemegeton Bop)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 807,
        name = "Danchi: Radio Control Tower (Unlimited∞Luv)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 808,
        name = "Danchi: Nebula Drink (Parallel Red)",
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
        id = 809,
        name = "Danchi: Nebula Drink (Aesthestic Water)",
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
        id = 810,
        name = "Danchi: Nebula Drink (Tropical Demolition)",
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
        id = 811,
        name = "Danchi: Devil Nebula",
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
        id = 812,
        name = "Danchi: Desirable Bear Chan Phone Charm",
        tags = {"Relic"},
    ),
    LocationData(
        id = 813,
        name = "Danchi: Inquisitive Apartment Murder Report",
        tags = {"Relic"},
    ),
    LocationData(
        id = 814,
        name = "Danchi: Efficacious Chillies",
        tags = {"Relic"},
    ),
    LocationData(
        id = 815,
        name = "Danchi: Discarded Pistachios",
        tags = {"Relic"},
    ),
    LocationData(
        id = 816,
        name = "Danchi: Gleaming Male Idol Card",
        tags = {"Relic"},
    ),
    LocationData(
        id = 817,
        name = "Danchi: Extrinsic Fossil",
        tags = {"Relic"},
    ),
    LocationData(
        id = 818,
        name = "Danchi: Contemplative Painting",
        tags = {"Relic"},
    ),
    LocationData(
        id = 819,
        name = "Danchi: Cute Tamago Phone Charm",
        tags = {"Relic"},
    ),
    LocationData(
        id = 820,
        name = "Danchi: Tremendous Game Cart",
        tags = {"Relic"},
    ),
    LocationData(
        id = 821,
        name = "Danchi: Joyous Fish Food",
        tags = {"Relic"},
    ),
    LocationData(
        id = 822,
        name = "Danchi: Shinji (northwestern corner)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 823,
        name = "Danchi: Shinji (southwestern corner)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 824,
        name = "Danchi: Shinji (5th floor)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 825,
        name = "Danchi: Shinji (rooftop)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 826,
        name = "Danchi: Shinji (northeastern corner)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 827,
        name = "Danchi: Shinji (Below walkway)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 828,
        name = "Danchi: Shinji (under seawall walkway)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 829,
        name = "Danchi: Carving (Crying Grudge)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 830,
        name = "Danchi: Starlight Skin (Grim Lotus)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 831,
        name = "Danchi: Starlight Skin (Beautiful Blossom)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 832,
        name = "Danchi: Starlight Skin (Bathed Towers)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 833,
        name = "Danchi: Starlight Skin (Dimensional Breakdown)",
        enabled_if = lambda options: options.enable_starlight_skins,
        rule = lambda state, options, player: (
            state.has("Imperfect Dominoes", player),
            state.has("Island Sequence Momento 020", player),
            state.has("Music Track - Go! Go! Style", player),
        ),
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 834,
        name = "Danchi: Starlight Skin (Ancient Battlefield)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 835,
        name = "Danchi: Starlight Skin (Symbol of a Kiss)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 836,
        name = "Danchi: Whisky Bottle (Evening Melancholy Whisky)",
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

D_ID_TO_NAME = {
    loc.id: loc.name
    for loc in D_LOCATIONS
}

D_NAME_TO_ID = {
    loc.name: loc.id
    for loc in D_LOCATIONS
}