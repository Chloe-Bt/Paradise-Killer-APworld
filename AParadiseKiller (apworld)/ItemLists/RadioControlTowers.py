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
    classification: ItemClassification = ItemClassification.useful

    # Requirements
    enabled_if: Callable = lambda options: options.enable_music_tracks

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"Music Track: {self.name}")


RADIO_ID = count(1400)
RADIO_ITEMS = [
    ItemData(
        id=next(RADIO_ID),
        name="Leaving",
        ingame_name="SoundTrack_Leaving",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="End of the World",
        ingame_name="SoundTrack_EndOfTheWorld",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="To The Heart",
        ingame_name="SoundTrack_ToTheHeart",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="Midori Eyes",
        ingame_name="SoundTrack_MidoriEyes",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="Lady Blue",
        ingame_name="SoundTrack_LadyBlue_Vaporwave_Ver",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="Sunset Song",
        ingame_name="SoundTrack_SunsetSong",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="Last Dance XX",
        ingame_name="SoundTrack_LastDanceXX",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="Ego 24-7",
        ingame_name="SoundTrack_EGO24"),
    ItemData(
        id=next(RADIO_ID),
        name="8th Street Rose",
        ingame_name="SoundTrack_8thStreetRose",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="House of Bliss",
        ingame_name="SoundTrack_HouseOfBliss",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="The Lemegeton Bop",
        ingame_name="SoundTrack_TheLemegetonBop",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="Unlimited∞Luv",
        ingame_name="SoundTrack_UnlimitedLuv",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="Headlights on the Shore",
        ingame_name="SoundTrack_HeadlightsOnTheShore",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="About That...",
        ingame_name="SoundTrack_AboutThat",
    ),
    ItemData(
        id=next(RADIO_ID),
        name="Go! Go! Style",
        ingame_name="SoundTrack_GOGOSTYLE",
        classification=ItemClassification.progression,
    ),
]

RADIO_ID_TO_NAME = {item.id: item.name for item in RADIO_ITEMS}
RADIO_NAME_TO_ID = {item.name: item.id for item in RADIO_ITEMS}
