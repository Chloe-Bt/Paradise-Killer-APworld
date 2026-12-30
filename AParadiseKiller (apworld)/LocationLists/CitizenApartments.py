from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Citizen Apartments"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


CA_ID = count(400)
CA_LOCATIONS = [
    LocationData(
        id=next(CA_ID),
        name="Island Sequence Memento 004",
        ingame_name="Collectable_Island004",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(CA_ID),
        name="Imperfect Dominoes",
        ingame_name="Collectable_dominoes",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Glistening Stone",
        ingame_name="Ghost_SlaughterRitual_Item",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Green Crest (Rooftop)",
        ingame_name="Crest_ApartmentStatue_01",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Green Crest (Narrow Alley)",
        ingame_name="Crest_ApartmentStatue_02",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Radio Control Tower (Lady Blue)",
        ingame_name="SoundTrack_LadyBlue_Vaporwave_Ver",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(CA_ID),
        name="Radio Control Tower (Sunset Song)",
        ingame_name="SoundTrack_SunsetSong",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(CA_ID),
        name="Radio Control Tower (Last Dance XX)",
        ingame_name="SoundTrack_LastDanceXX",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(CA_ID),
        name="Radio Control Tower (Ego 24-7)",
        ingame_name="SoundTrack_EGO24",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(CA_ID),
        name="Nubula Drink (Cool Melon)",
        ingame_name="Collectable_Drink_CoolMelon_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Nubula Drink (Acid's Favorite)",
        ingame_name="Collectable_Drink_Acid_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Nubula Drink (Lost Mountain Water)",
        ingame_name="Lost Mountain Water",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Nubula Drink (Water)",
        ingame_name="Collectable_Drink_Water_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Nubula Drink (Evening Haze)",
        ingame_name="Collectable_Drink_EveningHaze_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Nubula Drink (Kill The Thirst)",
        ingame_name="Collectable_Drink_KillTheThirst_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Grubby Skimming Runes",
        ingame_name="Collectable_SkimmingRune",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Glinting Golden Crown",
        ingame_name="Collectable_GoldenCrown",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Gaudy Blood Pendant",
        ingame_name="Collectable_BloodPendant",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Suspicious Video Tape",
        ingame_name="Collectable_videotape",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Cheerful Children's Book",
        ingame_name="Collectable_ChildrenBook",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Fancy Playing Cards",
        ingame_name="Collectable_PlayingCards",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Dazzling Obelisk charm",
        ingame_name="Collectable_ObeliskCharm",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Absurd Message Stones",
        ingame_name="Collectable_MessageStones",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Malicious Secretive Cassette",
        ingame_name="Collectable_SecretiveCassette",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Ill-Fated Ring Pulls",
        ingame_name="Collectable_RingPulls",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Righteous Monserrat T-shirt",
        ingame_name="Collectable_MonserratTshirt",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Enchanting Blood Charm",
        ingame_name="Collectable_BloodCharm",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Collectable_AbandonedDiary",
        ingame_name="",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Lurid Crimson Acid Phone Charm",
        ingame_name="phonecharm_crimson",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Questionable Donation",
        ingame_name="Collectable_droppedcoins",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Resonant Photo of a Man",
        ingame_name="Collectable_PhotoOfMan",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Wonderful Crystallized Tears",
        ingame_name="Collectable_CrystallizedTears",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Nostalgic Fallen Rose",
        ingame_name="Collectable_FallenRose",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Abnormal Butterfly",
        ingame_name="Collectable_Butterfly",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Polished Badge",
        ingame_name="Collectable_CrimeClanBadge",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Wistful Lovers Padlock",
        ingame_name="Collectable_LoversPadlock",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Recondite Ornate Book",
        ingame_name="Collectable_ornatebook",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Knowledgeable Listening Device",
        ingame_name="Collectable_ListeningDevice",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Tawdry Poster",
        ingame_name="Collectable_CrimsonAcidPoster",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Dazzling Obelisk Charm",
        ingame_name="Collectable_ObeliskCharm",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Descriptive River Power Station Schedule",
        ingame_name="Collectable_River_Power_Schedule",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Fascinating Grasshopper",
        ingame_name="Collectable_Grasshopper",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (sewer entrance)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (rooftop Silent Goat Apartments)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (pool Silent Goat Apartment)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (ground floor Lost Love Residential)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (thin metal tower)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (rooftop Another Dusk Apartment)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (storage shed Another Dusk Apartment)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (rooftop Poisoned Throne Apartments)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Shinji (stairwell Dreaded Hero Apartments)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(CA_ID),
        name="Carving (Enchanted Blue)",
        ingame_name="Collectable_ShrineCarving_EnchantedBlue",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(CA_ID),
        name="Carving (Silent Goat)",
        ingame_name="Collectable_ShrineCarving_SilentGoat",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Symbol of the Secretary)",
        ingame_name="StarlightSkin_34",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Verdant)",
        ingame_name="StarlightSkin_02",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        ingame_name="StarlightSkin_05",
        loc_type="item",
        name="Starlight Skin (Warmth of the Moon)",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Symbols of the Possessed)",
        ingame_name="StarlightSkin_28",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Creeping Flora)",
        ingame_name="StarlightSkin_03",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Incomprehensible Starlight)",
        ingame_name="StarlightSkin_35",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Inscribed in the Surface)",
        ingame_name="StarlightSkin_Default",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Investigation Freak)",
        ingame_name="StarlightSkin_cbedford_lovedies",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Glimpse of Serenity)",
        ingame_name="StarlightSkin_41",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Impassable Space)",
        ingame_name="StarlightSkin_42",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Possible Crucible)",
        ingame_name="StarlightSkin_43",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (A Billion Stars)",
        ingame_name="StarlightSkin_44",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Fleeing Moon)",
        ingame_name="StarlightSkin_45",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Skin (Pop Art)",
        ingame_name="StarlightSkin_46",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(CA_ID),
        name="Starlight Upgrade (Cosmos)",
        ingame_name="SymbolSDCard_Sky",
        loc_type="item",
    ),
    LocationData(
        id=next(CA_ID),
        name="Whisky Bottle (No Reality Whisky)",
        ingame_name="Whisky_001",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]

CA_ID_TO_NAME = {loc.id: loc.name for loc in CA_LOCATIONS}
CA_NAME_TO_ID = {loc.name: loc.id for loc in CA_LOCATIONS}