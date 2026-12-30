from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Dead Zone"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


DZ_ID = count(900)
DZ_LOCATIONS = [
    LocationData(
        id=next(DZ_ID),
        name="Island Sequence 016 Memento",
        ingame_name="Collectable_Island016",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(DZ_ID),
        name="Island Sequence 017 Memento",
        ingame_name="Collectable_Island017",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(DZ_ID),
        name="Nebula Drink (Blood Fountain)",
        ingame_name="Collectable_Drink_Fountain_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(DZ_ID),
        name="Shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(DZ_ID),
        name="Carving (Dying from Sadness)",
        ingame_name="Collectable_ShrineCarving_DyingFromSadness",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
        rule=Has("Blue Crest"),
    ),
    LocationData(
        id=next(DZ_ID),
        name="Whisky Bottle (Winning Devil Whisky)",
        ingame_name="Whisky_009",
        loc_type="item",
        enabled_if=lambda options: (
            options.enable_whisky_bottles or options.goal == "lady_whisky_dies"
        ),
        rule=alcohol_license_rule,
    ),
]

DZ_ID_TO_NAME = {loc.id: loc.name for loc in DZ_LOCATIONS}
DZ_NAME_TO_ID = {loc.name: loc.id for loc in DZ_LOCATIONS}
