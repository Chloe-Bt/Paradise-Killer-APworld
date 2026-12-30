from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Deep Factory Entrance"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


DFE_ID = count(1000)
DFE_LOCATIONS = [
    LocationData(
        id=next(DFE_ID),
        name="Island Sequence 007 Memento",
        ingame_name="Collectable_Island007",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Island Sequence 008 Memento",
        ingame_name="Collectable_Island008",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Island Sequence 009 Memento",
        ingame_name="Collectable_Island009",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Lydia's Space Helmet",
        ingame_name="SealSecond_Lydia_SpaceHelmet",
        loc_type="item",
    ),
    LocationData(
        id=next(DFE_ID),
        name="Crane System Unlock Card",
        ingame_name="Factory_EmployeeCard",
        loc_type="item",
    ),
    LocationData(
        id=next(DFE_ID),
        name="Recording 003",
        ingame_name="Collectable_Transmission_003",
        loc_type="item",
        enabled_if=lambda options: options.enable_recordings,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Shinji (east warehouse)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Shinji (shore west of warehouse)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Shinji (grassy cliffs)",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Carving (Blood Dancer)",
        ingame_name="Collectable_BlooD_Dancer_eye",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Carving (Dire Rose)",
        ingame_name="Collectable_ShrineCarving_DireRose",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Starlight Skin (Idyllic Beach)",
        ingame_name="StarlightSkin_19",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(DFE_ID),
        name="Starlight Skin (Terrifying Shallows)",
        ingame_name="StarlightSkin_20",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
]
"""
LocationData(
    id = next(DFE_ID),
    name = "Starlight Upgrade (Worship)",
    enabled_if = lambda options: (
        (options.enable_nebula_drinks
        or options.goal.value == options.goal.option_lady_soda_dies)
        and options.number_nebula_drinks.value >= 10
    ),
    rule = lambda state, options, player: (
        state.count_group_unique("Nebula Soda Drinks", player) >= 10
    ),
),
""",

DFE_ID_TO_NAME = {loc.id: loc.name for loc in DFE_LOCATIONS}
DFE_NAME_TO_ID = {loc.name: loc.id for loc in DFE_LOCATIONS}
