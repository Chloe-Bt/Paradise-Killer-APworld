from dataclasses import dataclass, field
from typing import Callable



def get_enabled_locations(enabled_settings: set[str]):
    return [
        loc for loc in CA_LOCATIONS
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
    region: str = "Citizen Apartments"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Citizin Apartments Locations
CA_LOCATIONS = [
    LocationData(
        id = 401,
        name = "Citizen Apartments: Island Sequence Momento 004",
        enabled_if = lambda options: options.enable_island_momentos,
        tags = {"Island Momento"},
    ),
    LocationData(
        id = 402,
        name = "Citizen Apartments: Imperfect Dominoes",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 403,
        name = "Citizen Apartments: Glistening Stone",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 404,
        name = "Citizen Apartments: Green Crest (Rooftop)",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 405,
        name = "Citizen Apartments: Green Crest (Narrow Alley)",
        tags = {"Key Item"},
    ),
    LocationData(
        id = 406,
        name = "Citizen Apartments: Radio Control Tower (Lady Blue)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 407,
        name = "Citizen Apartments: Radio Control Tower (Sunset Song)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 408,
        name = "Citizen Apartments: Radio Control Tower (Last Dance XX)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 409,
        name = "Citizen Apartments: Radio Control Tower (Ego 24-7)",
        enabled_if = lambda options: options.enable_music_tracks,
        tags = {"Radio Control Tower"},
    ),
    LocationData(
        id = 410,
        name = "Citizen Apartments: Nubula Drink (Cool Melon)",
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
        id = 411,
        name = "Citizen Apartments: Nubula Drink (Acid's Favorite)",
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
        id = 412,
        name = "Citizen Apartments: Nubula Drink (Lost Mountain Water)",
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
        id = 413,
        name = "Citizen Apartments: Nubula Drink (Water)",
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
        id = 414,
        name = "Citizen Apartments: Nubula Drink (Evening Haze)",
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
        id = 415,
        name = "Citizen Apartments: Nubula Drink (Kill The Thirst)",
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
        id = 416,
        name = "Citizen Apartments: Grubby Skimming Runes",
        tags = {"Relic"},
    ),
    LocationData(
        id = 417,
        name = "Citizen Apartments: Glinting Golden Crown",
        tags = {"Relic"},
    ),
    LocationData(
        id = 418,
        name = "Citizen Apartments: Gaudy Blood Pendant",
        tags = {"Relic"},
    ),
    LocationData(
        id = 419,
        name = "Citizen Apartments: Suspicious Video Tape",
        tags = {"Relic"},
    ),
    LocationData(
        id = 420,
        name = "Citizen Apartments: Cheerful Children's Book",
        tags = {"Relic"},
    ),
    LocationData(
        id = 421,
        name = "Citizen Apartments: Fancy Playing Cards",
        tags = {"Relic"},
    ),
    LocationData(
        id = 422,
        name = "Citizen Apartments: Dazzling Obelisk charm",
        tags = {"Relic"},
    ),
    LocationData(
        id = 423,
        name = "Citizen Apartments: Absurd Message Stones",
        tags = {"Relic"},
    ),
    LocationData(
        id = 424,
        name = "Citizen Apartments: Malicious Secretive Cassette",
        tags = {"Relic"},
    ),
    LocationData(
        id = 425,
        name = "Citizen Apartments: Ill-fated Ring Pulls",
        tags = {"Relic"},
    ),
    LocationData(
        id = 426,
        name = "Citizen Apartments: Righteous Monserrat T-Shirt",
        tags = {"Relic"},
    ),
    LocationData(
        id = 427,
        name = "Citizen Apartments: Enchanting Blood Charm",
        tags = {"Relic"},
    ),
    LocationData(
        id = 428,
        name = "Citizen Apartments: Incoherent Abandoned Diary",
        tags = {"Relic"},
    ),
    LocationData(
        id = 429,
        name = "Citizen Apartments: Lurid Crimson Acid Phone Charm",
        tags = {"Relic"},
    ),
    LocationData(
        id =430 ,
        name = "Citizen Apartments: Questionable Donation",
        tags = {"Relic"},
    ),
    LocationData(
        id = 431,
        name = "Citizen Apartments: Resonant Photo of a Man",
        tags = {"Relic"},
    ),
    LocationData(
        id = 432,
        name = "Citizen Apartments: Wonderful Crystallized Tears",
        tags = {"Relic"},
    ),
    LocationData(
        id = 433,
        name = "Citizen Apartments: Nostalgic Fallen Rose",
        tags = {"Relic"},
    ),
    LocationData(
        id = 434,
        name = "Citizen Apartments: Abnormal Butterfly",
        tags = {"Relic"},
    ),
    LocationData(
        id = 435,
        name = "Citizen Apartments: Polished Badge",
        tags = {"Relic"},
    ),
    LocationData(
        id = 436,
        name = "Citizen Apartments: Wistful Lovers Padlock",
        tags = {"Relic"},
    ),
    LocationData(
        id = 437,
        name = "Citizen Apartments: Recondite Ornate Book",
        tags = {"Relic"},
    ),
    LocationData(
        id = 438,
        name = "Citizen Apartments: Knowledgeable Listening Device",
        tags = {"Relic"},
    ),
    LocationData(
        id =439 ,
        name = "Citizen Apartments: Tawdry Poster",
        tags = {"Relic"},
    ),
    LocationData(
        id = 440,
        name = "Citizen Apartments: Dazzling Obelisk Charm",
        tags = {"Relic"},
    ),
    LocationData(
        id = 441,
        name = "Citizen Apartments: Descriptive River Power Station Schedule",
        tags = {"Relic"},
    ),
    LocationData(
        id = 442,
        name = "Citizen Apartments: Fascinating Grasshopper",
        tags = {"Relic"},
    ),
    LocationData(
        id = 443,
        name = "Citizen Apartments: Shinji (sewer entrance)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 444,
        name = "Citizen Apartments: Shinji (rooftop Silent Goat Apartments)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 445,
        name = "Citizen Apartments: Shinji (pool Silent Goat Apartment)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 446,
        name = "Citizen Apartments: Shinji (ground floor Lost Love Residential)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 447,
        name = "Citizen Apartments: Shinji (thin metal tower)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            (not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player))
            and state.has("LLD Upgrade: Double Jump", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 448,
        name = "Citizen Apartments: Shinji (rooftop Another Dusk Apartment)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 449,
        name = "Citizen Apartments: Shinji (storage shed Another Dusk Apartment)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 450,
        name = "Citizen Apartments: Shinji (rooftop Poisoned Throne Apartments)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 451,
        name = "Citizen Apartments: Shinji (stairwell Dreaded Hero Apartments)",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = lambda state, options, player: (
            not options.enable_demon_translator
            or state.has("Demon Translator (unlocks Shinji locations)", player)
        ),
        tags = {"Shinji"},
    ),
    LocationData(
        id = 452,
        name = "Citizen Apartments: Carving (Enchanted Blue)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 453,
        name = "Citizen Apartments: Carving (Silent Goat)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
    LocationData(
        id = 454,
        name = "Citizen Apartments: Starlight Skin (Symbol of the Secretary)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 455,
        name = "Citizen Apartments: Starlight Skin (Verdant)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 456,
        name = "Citizen Apartments: Starlight Skin (Warmth of the Moon)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 457,
        name = "Citizen Apartments: Starlight Skin (Symbols of the Possessed)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 458,
        name = "Citizen Apartments: Starlight Skin (Creeping Flora)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 459,
        name = "Citizen Apartments: Starlight Skin (Incomprehensible Starlight)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 460,
        name = "Citizen Apartments: Starlight Skin (Inscribed in the Surface)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 461,
        name = "Citizen Apartments: Starlight Skin (Investigation Freak)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 462,
        name = "Citizen Apartments: Starlight Skin (Glimpse of Serenity)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 463,
        name = "Citizen Apartments: Starlight Skin (Impassable Space)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 464,
        name = "Citizen Apartments: Starlight Skin (Possible Crucible)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 465,
        name = "Citizen Apartments: Starlight Skin (A Billion Stars)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 466,
        name = "Citizen Apartments: Starlight Skin (Fleeing Moon)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 467,
        name = "Citizen Apartments: Starlight Skin (Pop Art)",
        enabled_if = lambda options: options.enable_starlight_skins,
        tags = {"Starlight Skin"},
    ),
    LocationData(
        id = 468,
        name = "Citizen Apartments: Starlight Upgrade (Cosmos)",
        tags = {"Starlight Upgrade"},
    ),
    LocationData(
        id = 469,
        name = "Citizen Apartments: Whisky Bottle (No Reality Whisky)",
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

CA_ID_TO_NAME = {
    loc.id: loc.name
    for loc in CA_LOCATIONS
}

CA_NAME_TO_ID = {
    loc.name: loc.id
    for loc in CA_LOCATIONS
}