from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Opulent Ziggurat"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


OZ_ID = count(1700)
OZ_LOCATIONS = [
    LocationData(
        id=next(OZ_ID),
        name="Island Sequence 014 Memento",
        ingame_name="Collectable_Island014",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Nebula Drink (Statue Mind)",
        ingame_name="Collectable_Drink_Statue",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Lucky Doll",
        ingame_name="Collectable_CrimsonAcidDoll",
        loc_type="item",
    ),
    LocationData(
        id=next(OZ_ID),
        name="Time Worn Blood Bowl",
        ingame_name="Collectable_Bowl",
        loc_type="item",
    ),
    LocationData(
        id=next(OZ_ID),
        name="Faulty Worship Stamp",
        ingame_name="Collectable_WorshipStamp",
        loc_type="item",
    ),
    LocationData(
        id=next(OZ_ID),
        name="Shinji",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Carving (Moonlight Petal)",
        ingame_name="Collectable_ShrineCarving_MoonlightPetal",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Carving (Shadow Zero)",
        ingame_name="Collectable_ShrineCarving_ShadowZero",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Carving (Vile Embrace)",
        ingame_name="Collectable_ShrineCarving_VileEmbrace",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Carving (Beautiful Spectre)",
        ingame_name="Collectable_ShrineCarving_BeautifulSpectre",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Carving (Destroyed Eden)",
        ingame_name="Collectable_ShrineCarving_DestroyedEden",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Starlight Skin (Inverted Pyramid)",
        ingame_name="StarlightSkin_38",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(OZ_ID),
        name="Starlight Skin (Holy Refinery)",
        ingame_name="Update_StarlightSkin_002",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
        rule=Has("LLD Upgrade: Air Dash") & Has("LLD Upgrade: Double Jump"),
    ),
]

OZ_ID_TO_NAME = {loc.id: loc.name for loc in OZ_LOCATIONS}
OZ_NAME_TO_ID = {loc.name: loc.id for loc in OZ_LOCATIONS}
