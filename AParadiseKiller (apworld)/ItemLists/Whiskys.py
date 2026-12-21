from dataclasses import dataclass, field
from typing import Callable

from BaseClasses import ItemClassification



@dataclass(frozen=True)
class ItemData:
    id: int
    name: str

    # Optional metadata
    copies: int = 1
    classification: Callable = lambda options: (
        ItemClassification.progression
        if options.goal == "lady_whisky_dies"
        else ItemClassification.filler
    )
    enabled_if: Callable = lambda options: (
        options.enable_whisky_bottles
        or options.goal == "lady_whisky_dies"
    )
    tags: set[str] = field(default_factory=lambda: {"Whisky Bottle"})



# Whisky Bottles Items
WHISKY_ITEMS = [
    ItemData(201, "Hair Trigger Whisky"),
    ItemData(202, "Grinning Helper Whisky"),
    ItemData(203, "No Reality Whisky"),
    ItemData(204, "An Answer Lost Whisky"),
    ItemData(205, "Chaos Domain Whisky"),
    ItemData(206, "A Gothic Second Whisky"),
    ItemData(207, "Winning Devil Whisky"),
    ItemData(208, "Evening Melancholy Whisky"),
    ItemData(209, "Code Whisky"),
    ItemData(210, "Dead Man's Ambitious Whisky"),
    ItemData(211, "No Warning Whisky"),
    ItemData(212, "Seven Spies Whisky"),
    ItemData(213, "Mikami's Masterpiece 4 Whisky"),
]

WHISKY_ID_TO_NAME = {
    item.id: item.name
    for item in WHISKY_ITEMS
}

WHISKY_NAME_TO_ID = {
    item.name: item.id
    for item in WHISKY_ITEMS
}
