from dataclasses import dataclass, field
from typing import Callable
from itertools import count

from BaseClasses import ItemClassification


@dataclass(frozen=True)
class ItemData:
    id: int
    name: str
    ingame_name: list[str]

    # Optional metadata
    item_type: str = "crest"
    copies: int = 1
    classification: ItemClassification = ItemClassification.progression

    # Requirements
    enabled_if: Callable | None = None

CREST_ID = count(600)
CREST_ITEMS = [
    ItemData(
        id=next(CREST_ID),
        name="Blue Crest",
        copies=3,
        ingame_name=["SuburbCrest_01", "SuburbCrest_02", "SuburbCrest_03"],
    ),
    ItemData(
        id=next(CREST_ID),
        name="Yellow Crest",
        copies=2,
        ingame_name=["Crest_DanchiLights_01", "Crest_DanchiLights_02"],
    ),
    ItemData(
        id=next(CREST_ID),
        name="Green Crest",
        copies=2,
        ingame_name=["Crest_ApartmentStatue_01", "Crest_ApartmentStatue_02"],
    ),
    ItemData(
        id=next(CREST_ID),
        name="Red Crest",
        copies=10,
        ingame_name=[
            "Crest_SyndicateArea_01",
            "Crest_SyndicateArea_02",
            "Crest_SyndicateArea_03",
            "Crest_SyndicateArea_04",
            "Crest_SyndicateArea_05",
            "Crest_SyndicateArea_06",
            "Crest_SyndicateArea_07",
            "Crest_SyndicateArea_08",
            "Crest_SyndicateArea_09",
            "Crest_SyndicateArea_10",
        ],
    ),
    ItemData(
        id=next(CREST_ID),
        name="Valve Handle",
        copies=3,
        ingame_name=["FarmValve_01", "FarmValve_02", "FarmValve_03"],
    ),
]

CREST_ID_TO_NAME = {item.id: item.name for item in CREST_ITEMS}
CREST_NAME_TO_ID = {item.name: item.id for item in CREST_ITEMS}
