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
    enabled_if: Callable = lambda options: options.enable_island_mementos
    tags: set[str] = field(default_factory=lambda: {"Island Memento"})



# Crests Items
IM_ITEMS = [
    ItemData(
        id=501,
        name="Island Sequence 001 Memento",
    ),
    ItemData(
        id=502,
        name="Island Sequence 002 Memento",
    ),
    ItemData(
        id=503,
        name="Island Sequence 003 Memento",
    ),
    ItemData(
        id=504,
        name="Island Sequence 004 Memento",
    ),
    ItemData(
        id=505,
        name="Island Sequence 005 Memento",
    ),
    ItemData(
        id=506,
        name="Island Sequence 006 Memento",
    ),
    ItemData(
        id=507,
        name="Island Sequence 007 Memento",
    ),
    ItemData(
        id=508,
        name="Island Sequence 008 Memento",
    ),
    ItemData(
        id=509,
        name="Island Sequence 009 Memento",
    ),
    ItemData(
        id=510,
        name="Island Sequence 010 Memento",
    ),
    ItemData(
        id=511,
        name="Island Sequence 011 Memento",
    ),
    ItemData(
        id=512,
        name="Island Sequence 012 Memento",
    ),
    ItemData(
        id=513,
        name="Island Sequence 013 Memento",
    ),
    ItemData(
        id=514,
        name="Island Sequence 014 Memento",
    ),
    ItemData(
        id=515,
        name="Island Sequence 015 Memento",
    ),
    ItemData(
        id=516,
        name="Island Sequence 016 Memento",
    ),
    ItemData(
        id=517,
        name="Island Sequence 017 Memento",
    ),
    ItemData(
        id=518,
        name="Island Sequence 018 Memento",
    ),
    ItemData(
        id=519,
        name="Island Sequence 019 Memento",
    ),
    ItemData(
        id=520,
        name="Island Sequence 020 Memento",
        classification = ItemClassification.progression
    ),
    ItemData(
        id=521,
        name="Island Sequence 021 Memento",
    ),
    ItemData(
        id=522,
        name="Island Sequence 022 Memento",
    ),
    ItemData(
        id=523,
        name="Island Sequence 023 Memento",
    ),
    ItemData(
        id=524,
        name="Island Sequence 024 Memento",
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