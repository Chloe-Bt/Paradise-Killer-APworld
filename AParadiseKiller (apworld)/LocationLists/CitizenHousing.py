from dataclasses import dataclass, field
from itertools import count
from typing import Callable

from rule_builder.rules import Has, Rule, CanReachRegion
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Citizen Housing"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


CH_ID = count(500)
CH_LOCATIONS = [
    LocationData(
        id=next(CH_ID),
        name="Island Sequence 005 Memento",
        ingame_name="Collectable_Island005",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CH_ID),
        name="Island Sequence 006 Memento",
        ingame_name="Collectable_Island006",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CH_ID),
        name="Island Sequence 015 Memento",
        ingame_name="Collectable_Island015",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CH_ID),
        name="Island Sequence 018 Memento",
        ingame_name="Collectable_Island018",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CH_ID),
        name="Island Sequence 022 Memento",
        ingame_name="Collectable_Island022",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CH_ID),
        name="Island Sequence 023 Memento",
        ingame_name="Collectable_Island023",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CH_ID),
        name="Island Sequence 024 Memento",
        ingame_name="Collectable_Island024",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CH_ID),
        name="Blue Crest (Behind Convenience Store)",
        ingame_name="SuburbCrest_02",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Blue Crest (In River)",
        ingame_name="SuburbCrest_01",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Dog Treats",
        ingame_name="dog_treat",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Creased Employee Card",
        ingame_name="ghost_powerstation_item",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Pile Bunker Gauntlets",
        ingame_name="PileBunkerGauntlets",
        loc_type="item",
        rule=Has("Starlight Upgrade: Worship") & Has("Starlight Upgrade: Pyramids"),
    ),
    LocationData(
        id=next(CH_ID),
        name="Radio Control Tower (8th Street Rose)",
        ingame_name="SoundTrack_8thStreetRose",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(CH_ID),
        name="Radio Control Tower (House of Bliss)",
        ingame_name="SoundTrack_HouseOfBliss",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(CH_ID),
        name="Nebula Drink (Sanitea)",
        ingame_name="Collectable_Drink_Sanity_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Nebula Drink (Crystal Sparkling Water)",
        ingame_name="Collectable_Drink_Crystal_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Nebula Drink (O.O.O.)",
        ingame_name="Collectable_Drink_OOO_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Give Dog Treats to Bear",
        loc_type="quest",
        rule=Has("Dog Treats"),
    ),
    LocationData(
        id=next(CH_ID),
        name="Inaccurate Alarm Clock",
        ingame_name="Collectable_alarmclock",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Coveted Loyalty Card",
        ingame_name="Collectable_LoyaltyCard",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Obsequious Love Letter",
        ingame_name="Collectable_RailgunLoveLetter",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Duplicated Rotten Eggs",
        ingame_name="Collectable_RottenEgg",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Fashionable Dead Nebula Phone Charm",
        ingame_name="phonecharm_deadnebula",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Idiotic Loyalty Levels",
        ingame_name="Collectable_Loyalty_Levels",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Wretched CD",
        ingame_name="Collectable_Music_EmbryonicGreatestHits",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Unavoidable Pain Pills",
        ingame_name="Collectable_PainPills",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Glittering Sequin Ward",
        ingame_name="Collectable_Sequins",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Shameful Fake Golden Crown",
        ingame_name="Collectable_BrokenGoldenCrown",
        loc_type="item",
    ),
    LocationData(
        id=next(CH_ID),
        name="Shinji (river behind park)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Shinji (two-storey apartment leading to Mountain Gorge)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Shinji (ladders atop deep factory)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Shinji (Atop a house oposite of Dead Zone)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Shinji (Leading to Dead Zone)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Carving (Endless Moon)",
        ingame_name="Collectable_ShrineCarving_EndlessMoon",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(CH_ID),
        name="Carving (Nightmare Revival)",
        ingame_name="Collectable_ShrineCarving_NightmareRevival",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(CH_ID),
        name="Starlight Skin (Blissful Sky)",
        ingame_name="StarlightSkin_09",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CH_ID),
        name="Starlight Skin (Vibing)",
        ingame_name="StarlightSkin_08",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CH_ID),
        name="Starlight Skin (Mysterious Carp)",
        ingame_name="StarlightSkin_11",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CH_ID),
        name="Starlight Skin (Hallowed Bamboo)",
        ingame_name="StarlightSkin_17",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CH_ID),
        name="Starlight Skin (Escape to the City)",
        ingame_name="StarlightSkin_36",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CH_ID),
        name="Starlight Skin (The Day Breaks)",
        ingame_name="Update_StarlightSkin_006",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CH_ID),
        name="Whisky Bottle (An Answer Lost Whisky)",
        ingame_name="Whisky_010",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Whisky Bottle (Chaos Domain Whisky)",
        ingame_name="Whisky_004",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
    LocationData(
        id=next(CH_ID),
        name="Whisky Bottle (A Gothic Second Whisky)",
        ingame_name="Whisky_003",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]

CH_ID_TO_NAME = {loc.id: loc.name for loc in CH_LOCATIONS}

CH_NAME_TO_ID = {loc.name: loc.id for loc in CH_LOCATIONS}
