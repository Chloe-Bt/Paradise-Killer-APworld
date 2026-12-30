from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule, CanReachRegion
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Danchi"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


D_ID = count(800)
D_LOCATIONS = [
    LocationData(
        id=next(D_ID),
        name="Complete Grieving Ghost Quest",
        loc_type="quest",
        rule=Has("Severed Arm"),
    ),
    LocationData(
        id=next(D_ID),
        name="Severed Arm",
        ingame_name="Ghost_SuburbMurders_Item",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Yellow Crest (Danchi tower)",
        ingame_name="Crest_DanchiLights_01",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Yellow Crest (walkway)",
        ingame_name="Crest_DanchiLights_02",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Radio Control Tower (The Lemegeton Bop)",
        ingame_name="SoundTrack_TheLemegetonBop",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(D_ID),
        name="Radio Control Tower (Unlimited∞Luv)",
        ingame_name="SoundTrack_UnlimitedLuv",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(D_ID),
        name="Nebula Drink (Parallel Red)",
        ingame_name="Collectable_Drink_ParallelRed_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Nebula Drink (Aesthestic Water)",
        ingame_name="Collectable_Drink_Aesthetic_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Nebula Drink (Tropical Demolition)",
        ingame_name="Collectable_Drink_TropicalDemolition2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Devil Nebula",
        ingame_name="Collectable_Drink_DevilNebula",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Desirable Bear Chan Phone Charm",
        ingame_name="Collectable_PhoneCharm",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Inquisitive Apartment Murder Report",
        ingame_name="Collectable_ApartmentMurderReport",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Efficacious Chillies",
        ingame_name="Collectable_Chillies",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Discarded Pistachios",
        ingame_name="Collectable_pistachios",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Gleaming Male Idol Card",
        ingame_name="Collectable_MaleIdol",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Extrinsic Fossil",
        ingame_name="Collectable_Fossil",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Contemplative Painting",
        ingame_name="Collectable_Lydia_Painting",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Cute Tamago Phone Charm",
        ingame_name="phonecharm_tamago",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Tremendous Game Cart",
        ingame_name="Collectable_GameCart_Wonton51",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Joyous Fish Food",
        ingame_name="Collectable_FishFood",
        loc_type="item",
    ),
    LocationData(
        id=next(D_ID),
        name="Shinji (northwestern corner)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Shinji (southwestern corner)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Shinji (5th floor)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Shinji (rooftop)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Shinji (northeastern corner)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Shinji (Below walkway)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Shinji (under seawall walkway)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(D_ID),
        name="Carving (Crying Grudge)",
        ingame_name="Collectable_ShrineCarving_CryingGrudge",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(D_ID),
        name="Starlight Skin (Grim Lotus)",
        ingame_name="StarlightSkin_16",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(D_ID),
        name="Starlight Skin (Beautiful Blossom)",
        ingame_name="StarlightSkin_14",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(D_ID),
        name="Starlight Skin (Bathed Towers)",
        ingame_name="StarlightSkin_15",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(D_ID),
        name="Starlight Skin (Dimensional Breakdown)",
        ingame_name="Update_StarlightSkin_007",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
        rule=(
            Has("Imperfect Dominoes")
            & (
                (Has("Island Sequence 020 Memento") | OptionFilter(EnableIslandMementos, False))
                & CanReachRegion("Court House")
            )
            & (Has("Music Track: Go! Go! Style") | OptionFilter(EnableMusicTracks, False))
        ),
    ),
    LocationData(
        id=next(D_ID),
        name="Starlight Skin (Ancient Battlefield)",
        ingame_name="Update_StarlightSkin_008",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(D_ID),
        name="Starlight Skin (Symbol of a Kiss)",
        ingame_name="StarlightSkin_31",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(D_ID),
        name="Whisky Bottle (Evening Melancholy Whisky)",
        ingame_name="Update_Whisky001",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]

D_ID_TO_NAME = {loc.id: loc.name for loc in D_LOCATIONS}
D_NAME_TO_ID = {loc.name: loc.id for loc in D_LOCATIONS}
