from dataclasses import dataclass, field
from typing import Callable
from itertools import count

from BaseClasses import ItemClassification


@dataclass(frozen=True)
class ItemData:
    id: int
    name: str
    ingame_name: str

    # Optional metadata
    item_type: str = "item"
    copies: int = 1
    classification: ItemClassification = ItemClassification.filler

    # Requirements
    enabled_if: Callable = lambda options: options.enable_starlight_skins

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"Starlight Skin: {self.name}")


STARLIGHTS_ID = count(900)
STARLIGHTS_ITEMS = [
    ItemData(
        id=next(STARLIGHTS_ID),
        name="A Billion Stars",
        ingame_name="StarlightSkin_44",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Ancient Battlefield",
        ingame_name="Update_StarlightSkin_008",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Ancient Text",
        ingame_name="StarlightSkin_37",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Aspirational View",
        ingame_name="StarlightSkin_06",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Bathed Towers",
        ingame_name="StarlightSkin_15",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Bear the Shiba",
        ingame_name="StarlightSkin_40",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Beautiful Blossom",
        ingame_name="StarlightSkin_14",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Blazing Sunset",
        ingame_name="StarlightSkin_13",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Blissful Sky",
        ingame_name="StarlightSkin_09",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Bridge to Nowhere",
        ingame_name="StarlightSkin_18",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="CD Soundtrack Cover",
        ingame_name="Update_StarlightSkin_CDCover",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Creeping Flora",
        ingame_name="StarlightSkin_03",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Dead Nebula",
        ingame_name="StarlightSkin_39",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Dimensional Breakdown",
        ingame_name="Update_StarlightSkin_007",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="End of Day",
        ingame_name="Update_StarlightSkin_001",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Escape to the City",
        ingame_name="StarlightSkin_36",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Final Moments",
        ingame_name="StarlightSkin_22",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Fleeing Moon",
        ingame_name="StarlightSkin_45",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Forbidden City",
        ingame_name="StarlightSkin_12",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Forfeited Desert",
        ingame_name="Update_StarlightSkin_004",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Glimpse of Serenity",
        ingame_name="StarlightSkin_41",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Grim Lotus",
        ingame_name="StarlightSkin_16",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Hallowed Bamboo",
        ingame_name="StarlightSkin_17",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Holy Refinery",
        ingame_name="Update_StarlightSkin_002",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Idol Starlight",
        ingame_name="StarlightSkin_04",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Idyllic Beach",
        ingame_name="StarlightSkin_19",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Impassable Space",
        ingame_name="StarlightSkin_42",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Incomprehensible Starlight",
        ingame_name="StarlightSkin_35",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Inscribed in the Surface",
        ingame_name="StarlightSkin_Default",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Inverted Pyramid",
        ingame_name="StarlightSkin_38",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Investigation Freak",
        ingame_name="StarlightSkin_cbedford_lovedies",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Loquacious Jellyfish",
        ingame_name="StarlightSkin_21",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Mysterious Carp",
        ingame_name="StarlightSkin_11",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Pop Art",
        ingame_name="StarlightSkin_46",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Possible Crucible",
        ingame_name="StarlightSkin_43",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Silent Watchers",
        ingame_name="Update_StarlightSkin_005",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbol of a Bar Master",
        ingame_name="StarlightSkin_32",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbol of a Kiss",
        ingame_name="StarlightSkin_31",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbol of the Secretary",
        ingame_name="StarlightSkin_34",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbols of a Warrior",
        ingame_name="StarlightSkin_23",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbols of an Architect",
        ingame_name="StarlightSkin_24",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbols of Day Break",
        ingame_name="StarlightSkin_26",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbols of Justice",
        ingame_name="StarlightSkin_29",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbols of Medication",
        ingame_name="StarlightSkin_27",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbols of Secrets",
        ingame_name="StarlightSkin_25",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbols of the Possessed",
        ingame_name="StarlightSkin_28",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Symbols of the Witness",
        ingame_name="StarlightSkin_33",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Terrifying Shallows",
        ingame_name="StarlightSkin_20",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="The Day Breaks",
        ingame_name="Update_StarlightSkin_006",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Transmission Tower",
        ingame_name="Update_StarlightSkin_003",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Tropical Starlight",
        ingame_name="StarlightSkin_07",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Verdant",
        ingame_name="StarlightSkin_02",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Vibing",
        ingame_name="StarlightSkin_08",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Warmth of the Moon",
        ingame_name="StarlightSkin_05",
    ),
    ItemData(
        id=next(STARLIGHTS_ID),
        name="Wonderful Skyline",
        ingame_name="StarlightSkin_10",
    ),
]

STARLIGHTS_ID_TO_NAME = {item.id: item.name for item in STARLIGHTS_ITEMS}
STARLIGHTS_NAME_TO_ID = {item.name: item.id for item in STARLIGHTS_ITEMS}
