from dataclasses import dataclass, field
from typing import Callable

from BaseClasses import ItemClassification



@dataclass(frozen=True)
class ItemData:
    id: int
    name: str

    # Optional metadata
    copies: int = 1
    classification: ItemClassification = ItemClassification.progression
    enabled_if: Callable | None = None
    tags: set[str] = field(default_factory=lambda: {"Crests"})



# Crests Items
CREST_ITEMS = [
    ItemData(
        id=601,
        name="Blue Crest",
        copies = 2,
    ),
    ItemData(
        id=602,
        name="Yellow Crest",
        copies = 2,
    ),
    ItemData(
        id=603,
        name="Green Crest",
        copies = 2,
    ),
    ItemData(
        id=604,
        name="Red Crest",
        copies = 10,
    ),
    ItemData(
        id=605,
        name="Valve Handle",
        copies = 3,
    ),
]

CREST_ID_TO_NAME = {
    item.id: item.name
    for item in CREST_ITEMS
}

CREST_NAME_TO_ID = {
    item.name: item.id
    for item in CREST_ITEMS
}



