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
    enabled_if: Callable = lambda options: options.enable_island_momentos
    tags: set[str] = field(default_factory=lambda: {"Island Momento"})



# Crests Items
IM_ITEMS = [
    ItemData(
        id=501,
        name="Island Sequence Momento 001",
    ),
    ItemData(
        id=502,
        name="Island Sequence Momento 002",
    ),
    ItemData(
        id=503,
        name="Island Sequence Momento 003",
    ),
    ItemData(
        id=504,
        name="Island Sequence Momento 004",
    ),
    ItemData(
        id=505,
        name="Island Sequence Momento 005",
    ),
    ItemData(
        id=506,
        name="Island Sequence Momento 006",
    ),
    ItemData(
        id=507,
        name="Island Sequence Momento 007",
    ),
    ItemData(
        id=508,
        name="Island Sequence Momento 008",
    ),
    ItemData(
        id=509,
        name="Island Sequence Momento 009",
    ),
    ItemData(
        id=510,
        name="Island Sequence Momento 010",
    ),
    ItemData(
        id=511,
        name="Island Sequence Momento 011",
    ),
    ItemData(
        id=512,
        name="Island Sequence Momento 012",
    ),
    ItemData(
        id=513,
        name="Island Sequence Momento 013",
    ),
    ItemData(
        id=514,
        name="Island Sequence Momento 014",
    ),
    ItemData(
        id=515,
        name="Island Sequence Momento 015",
    ),
    ItemData(
        id=516,
        name="Island Sequence Momento 016",
    ),
    ItemData(
        id=517,
        name="Island Sequence Momento 017",
    ),
    ItemData(
        id=518,
        name="Island Sequence Momento 018",
    ),
    ItemData(
        id=519,
        name="Island Sequence Momento 019",
    ),
    ItemData(
        id=520,
        name="Island Sequence Momento 020",
        classification = ItemClassification.progression
    ),
    ItemData(
        id=521,
        name="Island Sequence Momento 021",
    ),
    ItemData(
        id=522,
        name="Island Sequence Momento 022",
    ),
    ItemData(
        id=523,
        name="Island Sequence Momento 023",
    ),
    ItemData(
        id=524,
        name="Island Sequence Momento 024",
    ),
]

IM_ID_TO_NAME = {
    item.id: item.name
    for item in IM_ITEMS
}

IM_NAME_TO_ID = {
    item.name: item.id
    for item in IM_ITEMS
}