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
    ingame_name: str
    copies: int = 1
    classification: Callable = lambda options: (
        ItemClassification.progression
        if options.goal == "lady_whisky_dies"
        else ItemClassification.filler
    )

    # Requirements
    enabled_if: Callable = lambda options: (
        options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
    )

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"Whisky Bottle: {self.name}")


WHISKY_ID = count(200)
WHISKY_ITEMS = [
    ItemData(id=next(WHISKY_ID), name="Hair Trigger Whisky", ingame_name="Whisky_012"),
    ItemData(id=next(WHISKY_ID), name="Grinning Helper Whisky", ingame_name="Whisky_011"),
    ItemData(id=next(WHISKY_ID), name="No Reality Whisky", ingame_name="Whisky_001"),
    ItemData(id=next(WHISKY_ID), name="An Answer Lost Whisky", ingame_name="Whisky_010"),
    ItemData(id=next(WHISKY_ID), name="Chaos Domain Whisky", ingame_name="Whisky_004"),
    ItemData(id=next(WHISKY_ID), name="A Gothic Second Whisky", ingame_name="Whisky_003"),
    ItemData(id=next(WHISKY_ID), name="Winning Devil Whisky", ingame_name="Whisky_009"),
    ItemData(id=next(WHISKY_ID), name="Evening Melancholy Whisky", ingame_name="Update_Whisky001"),
    ItemData(id=next(WHISKY_ID), name="CODE Whisky", ingame_name="Whisky_005"),
    ItemData(id=next(WHISKY_ID), name="Dead Man's Ambitious Whisky", ingame_name="Whisky_002"),
    ItemData(id=next(WHISKY_ID), name="No Warning Whisky", ingame_name="Whisky_008"),
    ItemData(id=next(WHISKY_ID), name="Seven Spies Whisky", ingame_name="Whisky_007"),
    ItemData(id=next(WHISKY_ID), name="Mikami's Masterpiece 4 Whisky", ingame_name="Whisky_006"),
]

WHISKY_ID_TO_NAME = {item.id: item.name for item in WHISKY_ITEMS}
WHISKY_NAME_TO_ID = {item.name: item.id for item in WHISKY_ITEMS}
