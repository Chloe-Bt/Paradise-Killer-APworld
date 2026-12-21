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
    enabled_if: Callable = lambda options: options.enable_shrines
    tags: set[str] = field(default_factory=lambda: {"Carving"})



# Carving Items
CARVING_ITEMS = [
    ItemData(
        id=701,
        name="Damned Harmony carving",
    ),
    ItemData(
        id=702,
        name="Silent Goat carving",
    ),
    ItemData(
        id=703,
        name="Blood Dancer carving",
    ),
    ItemData(
        id=704,
        name="Dire Rose carving",
    ),
    ItemData(
        id=705,
        name="Cosmic Deceit carving",
    ),
    ItemData(
        id=706,
        name="Endless Moon carving",
    ),
    ItemData(
        id=707,
        name="Nightmare Revival carving",
    ),
    ItemData(
        id=708,
        name="Enchanted Blue carving",
    ),
    
    
    ItemData(
        id=710,
        name="New Night carving",
    ),
    ItemData(
        id=711,
        name="Dying From Sadness carving",
    ),
    ItemData(
        id=712,
        name="Crying Grudge carving",
    ),
    ItemData(
        id=713,
        name="Lost Pain carving",
    ),
    ItemData(
        id=714,
        name="Zealous carving",
        classification = ItemClassification.progression
    ),
    ItemData(
        id=715,
        name="Beautiful Spectre carving",
    ),
    ItemData(
        id=716,
        name="Destroyed Eden carving",
    ),
    ItemData(
        id=717,
        name="Moonlight Petal carving",
    ),
    ItemData(
        id=718,
        name="Shadow Zero carving",
    ),
    ItemData(
        id=719,
        name="Vile Embrace carving",
    ),
]

CARVING_ID_TO_NAME = {
    item.id: item.name
    for item in CARVING_ITEMS
}

CARVING_NAME_TO_ID = {
    item.name: item.id
    for item in CARVING_ITEMS
}
