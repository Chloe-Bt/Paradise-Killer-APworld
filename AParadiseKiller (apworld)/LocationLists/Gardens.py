from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Gardens"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


G_ID = count(1300)
G_LOCATIONS = [
    LocationData(
        id=next(G_ID),
        name="Complete Searching Ghost Quest",
        loc_type="quest",
        rule=Has("Vampire Report"),
    ),
    LocationData(
        id=next(G_ID),
        name="Complete Ghost Anarchic Quest",
        loc_type="quest",
        rule=Has("Glistening Stone"),
    ),
    LocationData(
        id=next(G_ID),
        name="Nebula Drink (Indefinable Spectrum)",
        ingame_name="Collectable_Drink_Coffee_2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(G_ID),
        name="Vapid Book",
        ingame_name="Collectable_Yuri_Book",
        loc_type="item",
    ),
    LocationData(
        id=next(G_ID),
        name="Fantastic Crystallized Tear Necklace",
        ingame_name="Collectable_CrystallizedTearsNecklace",
        loc_type="item",
    ),
    LocationData(
        id=next(G_ID),
        name="Splendid Pamphlet",
        ingame_name="Collectable_CelebratoryGardens",
        loc_type="item",
    ),
    LocationData(
        id=next(G_ID),
        name="Shinji",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(G_ID),
        name="Starlight Skin (Symbols of a Warrior)",
        ingame_name="StarlightSkin_23",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(G_ID),
        name="Starlight Skin (Final Moments)",
        ingame_name="StarlightSkin_22",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
]

G_ID_TO_NAME = {loc.id: loc.name for loc in G_LOCATIONS}
G_NAME_TO_ID = {loc.name: loc.id for loc in G_LOCATIONS}
