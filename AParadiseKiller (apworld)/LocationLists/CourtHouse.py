from dataclasses import dataclass, field
from itertools import count
from typing import Callable

from rule_builder.rules import Has, Rule, CanReachRegion
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Court House"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None
    
    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


CHC_ID = count(700)
CHC_LOCATIONS = [
    LocationData(
        id = next(CHC_ID),
        name = "Island Sequence 020 Memento",
        ingame_name="Collectable_Island020",
        loc_type="item",
        enabled_if = lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id = next(CHC_ID),
        name = "Shinji (outside Court House)",
        loc_type="shinji",
        enabled_if = lambda options: options.enable_shinji_locations,
        rule = demon_translator_rule,
    ),
    LocationData(
        id = next(CHC_ID),
        name = "Starlight Skin (Symbols of Justice)",
        ingame_name="StarlightSkin_29",
        loc_type="item",
        enabled_if = lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id = next(CHC_ID),
        name = "LLD's blood Vial",
        ingame_name="LD_BloodVial",
        loc_type="item",
    ),
    LocationData(
        id = next(CHC_ID),
        name = "Henry Division Blood Sample",
        ingame_name="SealThird_HenryBloodSample",
        loc_type="item",
    ),
]

CHC_ID_TO_NAME = {
    loc.id: loc.name
    for loc in CHC_LOCATIONS
}

CHC_NAME_TO_ID = {
    loc.name: loc.id
    for loc in CHC_LOCATIONS
}