from dataclasses import dataclass, field
from typing import Callable

from BaseClasses import ItemClassification



@dataclass(frozen=True)
class ItemData:
    id: int
    name: str

    # Optional metadata
    copies: int = 1
    classification: ItemClassification = ItemClassification.filler
    enabled_if: Callable = lambda options: options.enable_recordings
    tags: set[str] = field(default_factory=lambda: {"Recording"})



# Recordings Items
RECORDING_ITEMS = [
    ItemData(
        id=801,
        name="Recording 001",
    ),
    ItemData(
        id=802,
        name="Recording 002",
    ),
    ItemData(
        id=803,
        name="Recording 003",
    ),
    ItemData(
        id=804,
        name="Recording 004",
    ),
    ItemData(
        id=805,
        name="Recording 005",
    ),
    ItemData(
        id=806,
        name="Recording 013",
    ),
]

RECORDING_ID_TO_NAME = {
    item.id: item.name
    for item in RECORDING_ITEMS
}

RECORDING_NAME_TO_ID = {
    item.name: item.id
    for item in RECORDING_ITEMS
}
