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
    classification: ItemClassification = ItemClassification.filler

    # Requirements
    enabled_if: Callable | None = None

    # Initialization
    def __post_init__(self):
        object.__setattr__(self, "name", f"Relic: {self.name}")


RELIC_ID = count(1300)
RELIC_ITEMS = [
    ItemData(
        id=next(RELIC_ID),
        name="Imperfect Dominoes",
        ingame_name="Collectable_dominoes",
        classification=ItemClassification.progression,
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Fascinating Grasshopper",
        ingame_name="Collectable_Grasshopper",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Playful Stones",
        ingame_name="Collectable_Stones",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Quivering Jellyfish Corpse",
        ingame_name="Collectable_Jellyfish",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Wistful Photo",
        ingame_name="Collectable_LDPhoto",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Dulled Percolator",
        ingame_name="Collectable_Percolator",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Well-read Book",
        ingame_name="Collectable_wellreadbook",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Desirable Bear Chan Phone Charm",
        ingame_name="Collectable_PhoneCharm",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Grubby Skimming Runes",
        ingame_name="Collectable_SkimmingRune",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="DEVIL NEBULA",
        ingame_name="Collectable_Drink_DevilNebula",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="DEADER NEBULA",
        ingame_name="Collectable_Drink_DeaderNebula",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="ANGEL NEBULA",
        ingame_name="Collectable_Drink_AngelNebula",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Inquisitive Apartment Murder Report",
        ingame_name="Collectable_ApartmentMurderReport",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Efficacious Chillies",
        ingame_name="Collectable_Chillies",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Discarded Pistachios",
        ingame_name="Collectable_pistachios",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Gleaming Male Idol Card",
        ingame_name="Collectable_MaleIdol",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Joyous Fish Food",
        ingame_name="Collectable_FishFood",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Glinting Golden Crown",
        ingame_name="Collectable_GoldenCrown",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Gaudy Blood Pendant",
        ingame_name="Collectable_BloodPendant",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Suspicious Video Tape",
        ingame_name="Collectable_videotape",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Cheerful Children's Book",
        ingame_name="Collectable_ChildrenBook",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Fancy Playing Cards",
        ingame_name="Collectable_PlayingCards",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Extrinsic Fossil",
        ingame_name="Collectable_Fossil",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Absurd Message Stones",
        ingame_name="Collectable_MessageStones",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Malicious Secretive Cassette",
        ingame_name="Collectable_SecretiveCassette",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Ill-fated Ring Pulls",
        ingame_name="Collectable_RingPulls",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Righteous Monserrat T-Shirt",
        ingame_name="Collectable_MonserratTshirt",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Enchanting Blood Charm",
        ingame_name="Collectable_BloodCharm",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Covetable Workers Reward",
        ingame_name="Collectable_Footbath",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Proud Pin Badge",
        ingame_name="Collectable_PinBadge",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Lurid Crimson Acid Phone Charm",
        ingame_name="phonecharm_crimson",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Questionable Donation",
        ingame_name="Collectable_droppedcoins",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Resonant Photo of a Man",
        ingame_name="Collectable_PhotoOfMan",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Wonderful Crystallised Tears",
        ingame_name="Collectable_CrystallizedTears",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Nostalgic Fallen Rose",
        ingame_name="Collectable_FallenRose",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Abnormal Butterfly",
        ingame_name="Collectable_Butterfly",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Polished Badge",
        ingame_name="Collectable_CrimeClanBadge",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Wistful Lovers Padlock",
        ingame_name="Collectable_LoversPadlock",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Incoherent Abandoned Diary",
        ingame_name="Collectable_AbandonedDiary",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Recondite Ornate Book",
        ingame_name="Collectable_ornatebook",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Knowledgeable Listening Device",
        ingame_name="Collectable_ListeningDevice",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Tawdry Poster",
        ingame_name="Collectable_CrimsonAcidPoster",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Dazzling Obelisk Charm",
        ingame_name="Collectable_ObeliskCharm",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Descriptive River Power Station Schedule",
        ingame_name="Collectable_River_Power_Schedule",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Exclusive Silent Goat Carving",
        ingame_name="Collectable_SilentTowerCarving",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Inaccurate Alarm Clock",
        ingame_name="Collectable_alarmclock",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Coveted Loyalty Card",
        ingame_name="Collectable_LoyaltyCard",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Obsequious Love Letter",
        ingame_name="Collectable_RailgunLoveLetter",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Duplicated Rotten Eggs",
        ingame_name="Collectable_RottenEgg",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Fashionable Dead Nebula Phone Charm",
        ingame_name="phonecharm_deadnebula",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Idiotic Loyalty Levels",
        ingame_name="Collectable_Loyalty_Levels",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Wretched CD",
        ingame_name="Collectable_Music_EmbryonicGreatestHits",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Unavoidable Pain Pills",
        ingame_name="Collectable_PainPills",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Glittering Sequin Ward",
        ingame_name="Collectable_Sequins",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Shameful Fake Golden Crown",
        ingame_name="Collectable_BrokenGoldenCrown",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Grotesque Pyramid Charms",
        ingame_name="Collectable_PyramidCharm",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Haunting Sculpture",
        ingame_name="Collectable_Sculpture",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Nauseating Offering Gems",
        ingame_name="Collectable_OfferingGems",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Contemplative Painting",
        ingame_name="Collectable_Lydia_Painting",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Cute Tamago Phone Charm",
        ingame_name="phonecharm_tamago",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Tremendous Game Cart",
        ingame_name="Collectable_GameCart_Wonton51",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Vapid Book",
        ingame_name="Collectable_Yuri_Book",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Splendid Pamphlet",
        ingame_name="Collectable_CelebratoryGardens",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Fantastic Crystallised Tear Necklace",
        ingame_name="Collectable_CrystallizedTearsNecklace",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Lucky Doll",
        ingame_name="Collectable_CrimsonAcidDoll",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Time Worn Blood Bowl",
        ingame_name="Collectable_Bowl",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Maddening Rare Plant",
        ingame_name="Collectable_PlantWitness",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Aromatic Mushroom",
        ingame_name="Collectable_mushroom",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Ill-Fated Pleading Letter",
        ingame_name="Collectable_PleadingLetter",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Ultimate Tea",
        ingame_name="Collectable_Tea",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Well-Loved Secateurs",
        ingame_name="Collectable_secateurs",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Polite Luxury Chocolates",
        ingame_name="Collectable_Luxury_Chocolates",
    ),
    ItemData(
        id=next(RELIC_ID),
        name="Despairing Diary",
        ingame_name="Collectable_WorkersDiary",
    ),
]

RELIC_ID_TO_NAME = {item.id: item.name for item in RELIC_ITEMS}
RELIC_NAME_TO_ID = {item.name: item.id for item in RELIC_ITEMS}
