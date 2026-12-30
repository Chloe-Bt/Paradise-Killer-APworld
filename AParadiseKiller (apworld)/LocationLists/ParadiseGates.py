from dataclasses import dataclass, field
from itertools import count
from typing import Callable

from rule_builder.rules import Has, Rule, CanReachRegion
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Paradise Gates"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None
    
    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


PG_ID = count(1900)
PG_LOCATIONS = [
    LocationData(
        id=next(PG_ID),
        name="Death Scream Device",
        ingame_name="HenrysEscape_Witness_AuralDeathScreamDevice",
        loc_type="item",
        rule=CanReachRegion("Danchi"),
    ),
    LocationData(
        id=next(PG_ID),
        name="Carving (Zealous)",
        ingame_name="Collectable_HolyFeeding",
        loc_type="item",
        rule=CanReachRegion("Danchi"),
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(PG_ID),
        name="Whisky Bottle (Hair Trigger Whisky)",
        ingame_name="Whisky_012",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule & CanReachRegion("Danchi"),
    ),
]

PG_ID_TO_NAME = {loc.id: loc.name for loc in PG_LOCATIONS}
PG_NAME_TO_ID = {loc.name: loc.id for loc in PG_LOCATIONS}
