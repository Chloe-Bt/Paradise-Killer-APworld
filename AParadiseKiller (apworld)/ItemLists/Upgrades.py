from dataclasses import dataclass, field
from typing import Callable
from itertools import count

from BaseClasses import ItemClassification


@dataclass(frozen=True)
class ItemData:
    id: int
    name: str
    item_type: str

    # Optional metadata
    ingame_name: str
    copies: int = 1
    classification: ItemClassification = ItemClassification.progression

    # Requirements
    enabled_if: Callable | None = None


UPGRADE_ID = count(400)
UPGRADE_ITEMS = [
    ItemData(
        id=next(UPGRADE_ID),
        name="Starlight Upgrade: Goat",
        item_type="item",
        ingame_name="starlight",
    ),
    ItemData(
        id=next(UPGRADE_ID),
        name="Starlight Upgrade: Cosmos",
        item_type="item",
        ingame_name="SymbolSDCard_Sky",
    ),
    ItemData(
        id=next(UPGRADE_ID),
        name="Starlight Upgrade: Worship",
        item_type="item",
        ingame_name="SymbolSDCard_Worship_FromVending",
    ),
    ItemData(
        id=next(UPGRADE_ID),
        name="Starlight Upgrade: Pyramids",
        item_type="item",
        ingame_name="SymbolSDCard_Pyramids",
    ),
    ItemData(
        id=next(UPGRADE_ID),
        name="LLD Upgrade: Meditate",
        item_type="knowledge",
        ingame_name="MeditationKnowledge",
    ),
    ItemData(
        id=next(UPGRADE_ID),
        name="LLD Upgrade: Air Dash",
        item_type="knowledge",
        ingame_name="DashKnowledge",
    ),
    ItemData(
        id=next(UPGRADE_ID),
        name="LLD Upgrade: Double Jump",
        item_type="knowledge",
        ingame_name="DoubleJumpKnowledge",
    ),
]

UPGRADE_ID_TO_NAME = {item.id: item.name for item in UPGRADE_ITEMS}
UPGRADE_NAME_TO_ID = {item.name: item.id for item in UPGRADE_ITEMS}
