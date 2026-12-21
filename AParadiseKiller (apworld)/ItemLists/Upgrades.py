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
    tags: set[str] = field(default_factory=lambda: {"Upgrades"})



# Upgrades Items
UPGRADE_ITEMS = [
    ItemData(401,       "Starlight Upgrade: Goat"),
    ItemData(402,     "Starlight Upgrade: Cosmos"),
    ItemData(403,    "Starlight Upgrade: Worship"),
    ItemData(404,   "Starlight Upgrade: Pyramids"),
    ItemData(405,   "LLD Upgrade: Meditate"),
    ItemData(406,       "LLD Upgrade: Air Dash"),
    ItemData(407,      "LLD Upgrade: Double Jump"),
]

UPGRADE_ID_TO_NAME = {
    item.id: item.name
    for item in UPGRADE_ITEMS
}

UPGRADE_NAME_TO_ID = {
    item.name: item.id
    for item in UPGRADE_ITEMS
}
