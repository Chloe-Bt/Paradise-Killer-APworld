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
    enabled_if: Callable = lambda options: options.enable_recordings


RECORDING_ID = count(800)
RECORDING_ITEMS = [
    ItemData(
        id=next(RECORDING_ID),
        name="Recording 001",
        ingame_name="Collectable_Transmission_001",
    ),
    ItemData(
        id=next(RECORDING_ID),
        name="Recording 002",
        ingame_name="Collectable_Transmission_002",
    ),
    ItemData(
        id=next(RECORDING_ID),
        name="Recording 003",
        ingame_name="Collectable_Transmission_003",
    ),
    ItemData(
        id=next(RECORDING_ID),
        name="Recording 004",
        ingame_name="Collectable_Transmission_004",
    ),
    ItemData(
        id=next(RECORDING_ID),
        name="Recording 005",
        ingame_name="Collectable_Transmission_005",
    ),
    ItemData(
        id=next(RECORDING_ID),
        name="Recording 013",
        ingame_name="Collectable_Transmission_013",
    ),
]

RECORDING_ID_TO_NAME = {item.id: item.name for item in RECORDING_ITEMS}
RECORDING_NAME_TO_ID = {item.name: item.id for item in RECORDING_ITEMS}
