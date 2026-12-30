from dataclasses import dataclass, field
from itertools import count

from rule_builder.rules import Has, Rule
from ..Rules import *


@dataclass(frozen=True)
class LocationData:
    id: int
    name: str
    region: str = "Syndicate HQ"
    ingame_name: str = ""
    loc_type: str = ""

    # Requirements
    enabled_if: Callable | None = None
    rule: Rule | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"{self.region}: {self.name}")


SHQ_ID = count(2600)
SHQ_LOCATIONS = [
    LocationData(
        id=next(SHQ_ID),
        name="Island Sequence 001 Memento",
        ingame_name="Collectable_Island001",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Island Sequence 002 Memento",
        ingame_name="Collectable_Island002",
        loc_type="item",
        enabled_if=lambda options: options.enable_island_mementos,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 1",
        ingame_name="Crest_SyndicateArea_01",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 2",
        ingame_name="Crest_SyndicateArea_02",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 3",
        ingame_name="Crest_SyndicateArea_03",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 4",
        ingame_name="Crest_SyndicateArea_04",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 5",
        ingame_name="Crest_SyndicateArea_05",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 6",
        ingame_name="Crest_SyndicateArea_06",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 7",
        ingame_name="Crest_SyndicateArea_07",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 8",
        ingame_name="Crest_SyndicateArea_08",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 9",
        ingame_name="Crest_SyndicateArea_09",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="red crest 10",
        ingame_name="Crest_SyndicateArea_10",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="blue crest (Syndicate HQ)",
        ingame_name="SuburbCrest_03",
        loc_type="item",
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Radio Control Tower (Leaving)",
        ingame_name="SoundTrack_Leaving",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Radio Control Tower (End of the World)",
        ingame_name="SoundTrack_EndOfTheWorld",
        loc_type="item",
        enabled_if=lambda options: options.enable_music_tracks,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Nebula Drink (Angel Ward)",
        ingame_name="Collectable_Drink_AngelWard2",
        loc_type="item",
        enabled_if=lambda options: options.enable_nebula_drinks or options.goal == "lady_soda_dies",
        rule=soda_license_rule,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Shinji (Along the eastern face)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Shinji (Along the eastern face)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Shinji (plaza)",
        loc_type="shinji",
        enabled_if=lambda options: options.enable_shinji_locations,
        rule=demon_translator_rule,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Carving (Damned Harmony)",
        ingame_name="Collectable_ShrineCarving_DamnedHarmony",
        loc_type="item",
        enabled_if=lambda options: options.enable_shrines,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Starlight Skin (Symbols of Day Break)",
        ingame_name="StarlightSkin_26",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Starlight Skin (Idol Starlight)",
        ingame_name="StarlightSkin_04",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
    LocationData(
        id=next(SHQ_ID),
        name="Starlight Skin (Bear the Shiba)",
        ingame_name="StarlightSkin_40",
        loc_type="item",
        enabled_if=lambda options: options.enable_starlight_skins,
    ),
]

SHQ_ID_TO_NAME = {loc.id: loc.name for loc in SHQ_LOCATIONS}
SHQ_NAME_TO_ID = {loc.name: loc.id for loc in SHQ_LOCATIONS}
