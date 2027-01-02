from dataclasses import dataclass, field
from typing import Callable
from itertools import count

from BaseClasses import ItemClassification


@dataclass(frozen=True)
class ItemData:
    id: int
    name: str
    item_type: str = "item"

    # Optional metadata
    ingame_name: str | None = None
    copies: int = 1
    classification: ItemClassification = ItemClassification.useful

    # Requirements
    enabled_if: Callable | None = None


# Blood Crystal Items
BC_ITEMS = [
    ItemData(
        id=1000,
        name="Blood Crystal",
        copies=0,
        classification=ItemClassification.filler,
    ),
]

BC_ID_TO_NAME = {item.id: item.name for item in BC_ITEMS}
BC_NAME_TO_ID = {item.name: item.id for item in BC_ITEMS}
