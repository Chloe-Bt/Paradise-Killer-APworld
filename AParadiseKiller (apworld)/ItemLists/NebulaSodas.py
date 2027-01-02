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
    classification: ItemClassification = ItemClassification.progression

    # Requirements
    enabled_if: Callable = lambda options: (
        options.enable_nebula_drinks
        or options.goal == "lady_soda_dies"
    )

    # Initialization
    def __post_init__(self):
        object.__setattr__(
            self, "name", f"Nebula Drink: {self.name}"
        )


SODA_ID = count(100)
SODA_ITEMS = [
    ItemData(
        id=next(SODA_ID),
        name="Angel Ward",
        ingame_name="Collectable_Drink_AngelWard2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Indefinable Spectrum",
        ingame_name="Collectable_Drink_Coffee_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Parasol",
        ingame_name="Collectable_Drink_Parasol_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Cool Melon",
        ingame_name="Collectable_Drink_CoolMelon_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Acid's Favorite",
        ingame_name="Collectable_Drink_Acid_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Lost Mountain Water",
        ingame_name="Collectable_Drink_LostMountain_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Water",
        ingame_name="Collectable_Drink_Water_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Evening Haze",
        ingame_name="Collectable_Drink_EveningHaze_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Kill The Thirst",
        ingame_name="Collectable_Drink_KillTheThirst_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Sanitea",
        ingame_name="Collectable_Drink_Sanity_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Crystal Sparkling Water",
        ingame_name="Collectable_Drink_Crystal_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="O.O.O.",
        ingame_name="Collectable_Drink_OOO_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Dead Moon",
        ingame_name="Collectable_Drink_DeadMoon_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Blood Fountain",
        ingame_name="Collectable_Drink_Fountain_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Parallel Red",
        ingame_name="Collectable_Drink_ParallelRed_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Aesthetic Water",
        ingame_name="Collectable_Drink_Aesthetic_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Tropical Demolition",
        ingame_name="Collectable_Drink_TropicalDemolition2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Pillar Flower",
        ingame_name="Collectable_Drink_Pillar",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Power of Goat Soda",
        ingame_name="Collectable_Drink_PowerOfGoat",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Statue Mind",
        ingame_name="Collectable_Drink_Statue",
    ),
    ItemData(
        id=next(SODA_ID),
        name="The Elusive Chocolate",
        ingame_name="Collectable_Drink_ElusiveChocolate_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Bizarre Lychee",
        ingame_name="Collectable_Drink_BizzareLychee_2",
    ),
    ItemData(
        id=next(SODA_ID),
        name="Provocative Flower",
        ingame_name="Collectable_Drink_Provocative",
    ),
]

SODA_ID_TO_NAME = {item.id: item.name for item in SODA_ITEMS}
SODA_NAME_TO_ID = {item.name: item.id for item in SODA_ITEMS}