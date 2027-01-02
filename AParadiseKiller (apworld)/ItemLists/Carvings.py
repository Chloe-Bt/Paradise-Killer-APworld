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
    enabled_if: Callable = lambda options: options.enable_shrines


CARVING_ID = count(700)
CARVING_ITEMS = [
    ItemData(
        id=next(CARVING_ID),
        name="Damned Harmony carving",
        ingame_name="Collectable_ShrineCarving_DamnedHarmony",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Silent Goat carving",
        ingame_name="Collectable_ShrineCarving_SilentGoat",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Blood Dancer carving",
        ingame_name="Collectable_ShrineCarving_BloodDancer",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Dire Rose carving",
        ingame_name="Collectable_ShrineCarving_DireRose",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Cosmic Deceit carving",
        ingame_name="Collectable_ShrineCarving_CosmicDeceit",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Endless Moon carving",
        ingame_name="Collectable_ShrineCarving_EndlessMoon",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Nightmare Revival carving",
        ingame_name="Collectable_ShrineCarving_NightmareRevival",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Enchanted Blue carving",
        ingame_name="YuriMotive_EnchantedBlueCarving",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="New Night carving",
        ingame_name="Collectable_ShrineCarving_NewNight",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Dying From Sadness carving",
        ingame_name="Collectable_ShrineCarving_DyingFromSadness",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Crying Grudge carving",
        ingame_name="Collectable_ShrineCarving_CryingGrudge",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Lost Pain carving",
        ingame_name="Collectable_ShrineCarving_LostPain",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Zealous carving",
        ingame_name="Collectable_HolyFeeding",
        classification=ItemClassification.progression,
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Beautiful Spectre carving",
        ingame_name="Collectable_ShrineCarving_BeautifulSpectre",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Destroyed Eden carving",
        ingame_name="Collectable_ShrineCarving_DestroyedEden",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Moonlight Petal carving",
        ingame_name="Collectable_ShrineCarving_MoonlightPetal",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Shadow Zero carving",
        ingame_name="Collectable_ShrineCarving_ShadowZero",
    ),
    ItemData(
        id=next(CARVING_ID),
        name="Vile Embrace carving",
        ingame_name="Collectable_ShrineCarving_VileEmbrace",
    ),
]

CARVING_ID_TO_NAME = {item.id: item.name for item in CARVING_ITEMS}
CARVING_NAME_TO_ID = {item.name: item.id for item in CARVING_ITEMS}
