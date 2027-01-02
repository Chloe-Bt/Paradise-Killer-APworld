from dataclasses import dataclass, field
from typing import Callable
from itertools import count

from BaseClasses import ItemClassification


@dataclass(frozen=True)
class ItemData:
    id: int
    name: str
    item_type: str = "custom item"

    # Optional metadata
    ingame_name: str | None = None
    copies: int = 1
    classification: ItemClassification = ItemClassification.progression

    #  Requirements
    enabled_if: Callable | None = None


KEY_ID = count(300)
KEY_ITEMS = [
    ItemData(
        id=next(KEY_ID),
        name="Farming Supplies (unlock the Agri Fields area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Beach Towel (unlock the Beach area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Apartement Key (unlock the Citizen Apartments area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="House Key (unlock the Citizen Housing area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Syndicate Pamphlet (unlock the Council Building area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Letter of Jury Duty (unlock the Court House area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Fishing Rod (unlock the Danchi area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Employee Card (unlock the Deep Factory Entrance area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Gardening Supplies (unlock the Gardens area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="HX's Spare Keys (unlock the K. HX's Workshop area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Goat, no not that goat (unlock the Mountain Gorge area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Holy Scriptures (unlock the Opulent Ziggurat area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="The Great Key (unlock the Paradise Gates area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Jetsky (unlock the Pyramid area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Hard Hat (unlock the Reality Folding Drive area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Yacht License (unlock the Doom Jazz's Yacht area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Master Key (unlock the Syndicate Apartments area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Syndicate Tear (unlock the Syndicate Graveyard area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Control Room Access (unlock the Syndicate HQ area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Prison Pass (unlock the Desolation Cell area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Ensignia (unlock the Marshal Barracks area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Gas Mask (unlock the Dead Zone area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Demon Translator (unlocks Shinji locations)",
        enabled_if=lambda options: options.enable_shinji_locations,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Soda License (unlock ability to buy soda cans)",
        enabled_if=lambda options: options.enable_soda_license,
    ),
    ItemData(
        id=next(KEY_ID),
        name="Alcohol License (unlock ability to get whisky bottles)",
        enabled_if=lambda options: options.enable_alcohol_license,
    ),
]

KEY_ID_TO_NAME = {item.id: item.name for item in KEY_ITEMS}
KEY_NAME_TO_ID = {item.name: item.id for item in KEY_ITEMS}
