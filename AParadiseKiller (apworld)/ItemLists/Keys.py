from dataclasses import dataclass, field
from typing import Callable

from BaseClasses import ItemClassification



@dataclass(frozen=True)
class ItemData:
    id: int
    name: str

    # Optional metadata
    copies: int = 1
    classification: ItemClassification = ItemClassification.progression
    enabled_if: Callable | None = None
    tags: set[str] = field(default_factory=lambda: {"Keys"})



# Keys Items ID's
KEY_ITEMS = [
    ItemData(
        id=301,
        name="Farming Supplies (unlock the Agri Fields area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=302,
        name="Beach Towel (unlock the Beach area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=303,
        name="Appartement Key (unlock the Citizen Apartments area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=304,
        name="House Key (unlock the Citizen Housing area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=305,
        name="Syndicate Pamphlet (unlock the Council Building area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=306,
        name="Letter of Jury Duty (unlock the Court House area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=307,
        name="Fishing Rod (unlock the Danchi area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=308,
        name="Employee Card (unlock the Deep Factory Entrance area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=309,
        name="Gardening Supplies (unlock the Gardens area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=310,
        name="HX's Spare Keys (unlock the K. HX's Workshop area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=311,
        name="Goat, no not that goat (unlock the Mountain Gorge area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=312,
        name="Holy Scriptures (unlock the Opulent Ziggurat area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=313,
        name="The Great Key (unlock the Paradise Gates area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=314,
        name="Jetsky (unlock the Pyramid area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=315,
        name="Hard Hat (unlock the Reality Folding Drive area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=319,
        name="Yacht License (unlock the Doom Jazz's Yacht area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=316,
        name="Master Key (unlock the Syndicate Apartments area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=317,
        name="Syndicate Tear (unlock the Syndicate Graveyard area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=318,
        name="Control Room Access (unlock the Syndicate HQ area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=320,
        name="Prison Pass (unlock the Desolation Cell area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=321,
        name="Ensignia (unlock the Marshal Barracks area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    ItemData(
        id=322,
        name="Gas Mask (unlock the Dead Zone area)",
        enabled_if=lambda options: options.enable_mapping_requirements,
    ),
    
    
    
    
    ItemData(
        id=330,
        name="Demon Translator (unlocks Shinji locations)",
        enabled_if=lambda options: options.enable_shinji_locations,
    ),
    ItemData(
        id=331,
        name="Soda License (unlock ability to buy soda cans)",
        enabled_if=lambda options: options.enable_soda_license,
    ),
    ItemData(
        id=332,
        name="Alcohol License (unlock ability to get whisky bottles)",
        enabled_if=lambda options: options.enable_alcohol_license,
    ),
]

KEY_ID_TO_NAME = {
    item.id: item.name
    for item in KEY_ITEMS
}

KEY_NAME_TO_ID = {
    item.name: item.id
    for item in KEY_ITEMS
}