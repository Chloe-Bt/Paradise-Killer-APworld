from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Mountain Gorge Tunnel"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


MGT_ID = count(2700)
MGT_LOCATIONS = [
    LocationData(
        id=next(MGT_ID),
        name="Island Sequence Memento 012",
        ingame_name="Collectable_Island012",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(MGT_ID),
        name="Despairing Diary",
        ingame_name="Collectable_WorkersDiary",
        loc_type="item",
    ),
    LocationData(
        id=next(MGT_ID),
        name="Shinji",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(MGT_ID),
        name="Carving (Cosmic Deceit)",
        ingame_name="Collectable_ShrineCarving_CosmicDeceit",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
]

MGT_ID_TO_NAME = {loc.id: loc.name for loc in MGT_LOCATIONS}
MGT_NAME_TO_ID = {loc.name: loc.id for loc in MGT_LOCATIONS}
