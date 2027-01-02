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
    enabled_if: Callable | None = None


KI_ID = count(1200)
KI_ITEMS = [
    ItemData(
        id=next(KI_ID),
        name="Pile Bunker Gauntlets",
        ingame_name="PileBunkerGauntlets",
    ),
    ItemData(
        id=next(KI_ID),
        name="Creased Employee Card",
        ingame_name="ghost_powerstation_item",
    ),
    ItemData(
        id=next(KI_ID),
        name="Glistening Stone",
        ingame_name="Ghost_SlaughterRitual_Item",
    ),
    ItemData(
        id=next(KI_ID),
        name="Crane System Unlock Card",
        ingame_name="Factory_EmployeeCard",
    ),
    ItemData(
        id=next(KI_ID),
        name="Death Scream Device",
        ingame_name="HenrysEscape_Witness_AuralDeathScreamDevice",
    ),
    ItemData(
        id=next(KI_ID),
        name="Customized Space Helmet",
        ingame_name="LD_space_helmet",
    ),
    ItemData(
        id=next(KI_ID),
        name="Lyrics",
        ingame_name="LydiaAndSamMotive_SongLyrics",
    ),
    ItemData(
        id=next(KI_ID),
        name="Dog Treats",
        ingame_name="dog_treat",
    ),
    ItemData(
        id=next(KI_ID),
        name="Severed Arm",
        ingame_name="Ghost_SuburbMurders_Item",
    ),
    ItemData(
        id=next(KI_ID),
        name="Corridor Key",
        ingame_name="corridor_key",
    ),
    ItemData(
        id=next(KI_ID),
        name="Space Helmet",
        ingame_name="SealSecond_Lydia_SpaceHelmet",
    ),
    ItemData(
        id=next(KI_ID),
        name="Lawless Blood Dancer Eye",
        ingame_name="Collectable_BlooD_Dancer_eye",
    ),
    ItemData(
        id=next(KI_ID),
        name="Locker Code",
        ingame_name="ghost_powerstation_code",
    ),
    ItemData(
        id=next(KI_ID),
        name="Protest Letter",
        ingame_name="Ghost_Protests_Item",
    ),
    ItemData(
        id=next(KI_ID),
        name="Vampire Report",
        ingame_name="Ghost_Vampire_Item",
    ),
]

KI_ID_TO_NAME = {item.id: item.name for item in KI_ITEMS}
KI_NAME_TO_ID = {item.name: item.id for item in KI_ITEMS}
