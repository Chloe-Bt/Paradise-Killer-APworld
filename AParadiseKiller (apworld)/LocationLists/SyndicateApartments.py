from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Syndicate Apartments"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


SA_ID = count(2400)
SA_LOCATIONS = [
    LocationData(
        id=next(SA_ID),
        name="Nebula Drink (Parasol)",
        ingame_name="Collectable_Drink_Parasol_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(SA_ID),
        name="Maddening Rare Plant",
        ingame_name="Collectable_PlantWitness",
        loc_type="item",
    ),
    LocationData(
        id=next(SA_ID),
        name="Aromatic Mushrooms",
        ingame_name="Collectable_mushroom",
        loc_type="item",
    ),
    LocationData(
        id=next(SA_ID),
        name="Ill-Fated Pleading Letter",
        ingame_name="Collectable_PleadingLetter",
        loc_type="item",
    ),
    LocationData(
        id=next(SA_ID),
        name="Ultimate Tea",
        ingame_name="Collectable_Tea",
        loc_type="item",
    ),
    LocationData(
        id=next(SA_ID),
        name="Well-Loved Secateurs",
        ingame_name="Collectable_secateurs",
        loc_type="item",
    ),
    LocationData(
        id=next(SA_ID),
        name="Polite Luxury Chocolates",
        ingame_name="Collectable_Luxury_Chocolates",
        loc_type="item",
    ),
    LocationData(
        id=next(SA_ID),
        name="Starlight Skin (Dead Nebula)",
        ingame_name="StarlightSkin_39",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
]

SA_ID_TO_NAME = {loc.id: loc.name for loc in SA_LOCATIONS}
SA_NAME_TO_ID = {loc.name: loc.id for loc in SA_LOCATIONS}
