from dataclasses import dataclass, field
from typing import Callable
from itertools import count

from BaseClasses import ItemClassification


@dataclass(frozen=True)
class ItemData:
    id: int
    name: str
    ingame_name: str

    # Optional metadata
    item_type: str = "item"
    copies: int = 1
    classification: ItemClassification = ItemClassification.filler

    # Requirements
    enabled_if: Callable = lambda options: options.enable_island_mementos


IM_ID = count(500)
IM_ITEMS = [
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 001 Memento",
        ingame_name="Collectable_Island001",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 002 Memento",
        ingame_name="Collectable_Island002",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 003 Memento",
        ingame_name="Collectable_Island003",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 004 Memento",
        ingame_name="Collectable_Island004",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 005 Memento",
        ingame_name="Collectable_Island005",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 006 Memento",
        ingame_name="Collectable_Island006",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 007 Memento",
        ingame_name="Collectable_Island007",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 008 Memento",
        ingame_name="Collectable_Island008",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 009 Memento",
        ingame_name="Collectable_Island009",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 010 Memento",
        ingame_name="Collectable_Island010",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 011 Memento",
        ingame_name="Collectable_Island011",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 012 Memento",
        ingame_name="Collectable_Island012",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 013 Memento",
        ingame_name="Collectable_Island013",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 014 Memento",
        ingame_name="Collectable_Island014",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 015 Memento",
        ingame_name="Collectable_Island015",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 016 Memento",
        ingame_name="Collectable_Island016",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 017 Memento",
        ingame_name="Collectable_Island017",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 018 Memento",
        ingame_name="Collectable_Island018",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 019 Memento",
        ingame_name="Collectable_Island019",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 020 Memento",
        ingame_name="Collectable_Island020",
        classification=ItemClassification.progression,
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 021 Memento",
        ingame_name="Collectable_Island021",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 022 Memento",
        ingame_name="Collectable_Island022",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 023 Memento",
        ingame_name="Collectable_Island023",
    ),
    ItemData(
        id=next(IM_ID),
        name="Island Sequence 024 Memento",
        ingame_name="Collectable_Island024",
    ),
]

IM_ID_TO_NAME = {item.id: item.name for item in IM_ITEMS}
IM_NAME_TO_ID = {item.name: item.id for item in IM_ITEMS}
