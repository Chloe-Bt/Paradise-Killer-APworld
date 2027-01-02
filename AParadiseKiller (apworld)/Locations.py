from typing import Dict, Callable

from BaseClasses import Location, Region
from ..AutoWorld import World
from ..generic.Rules import add_rule, set_rule

from . import ParadiseKillerOptions

from .ItemLists.Upgrades import *
from .ItemLists.Keys import *
from .ItemLists.NebulaSodas import *
from .ItemLists.Whiskys import *

from .LocationLists import (
    AgriFields,
    Beach,
    CitizenApartments,
    CitizenHousing,
    CouncilBuilding,
    CourtHouse,
    Danchi,
    DeadZone,
    DeepFactoryEntrance,
    DesolationCell,
    DoomJazzYacht,
    Gardens,
    IdleLands,
    KHXWorkshop,
    MarshalBarracks,
    MountainGorge,
    MountainGorgeTunnel,
    OpulentZiggurat,
    ParadiseGates,
    Pyramid,
    RealityFoldingDrive,
    SecretBunker,
    SyndicateApartments,
    SyndicateGraveyard,
    SyndicateHQ,
)

from rule_builder.rules import Has, True_, Rule


class ParadiseKillerLocation(Location):
    game: str = "Paradise Killer"

    def __init__(self, player, location_name, location_id, region):
        super().__init__(player, location_name, location_id, region)


def get_location_dict():
    return {loc.name: loc.id for loc in get_all_locations()}


def create_locations(world: World, regions: Dict[str, Region], options: ParadiseKillerOptions):
    for loc_data in get_enabled_locations(options):
        region = regions[loc_data.region]
        loc = ParadiseKillerLocation(world.player, loc_data.name, loc_data.id, region)

        if loc_data.rule is not None:
            world.set_rule(loc, loc_data.rule)
            
        region.locations.append(loc)


def get_enabled_locations(options):
    return [loc for loc in get_all_locations() if loc.enabled_if is None or loc.enabled_if(options)]


def get_all_locations():
    ALL_LOCATIONS = (
        AgriFields.AF_LOCATIONS
        + IdleLands.IL_LOCATIONS
        + DeadZone.DZ_LOCATIONS
        + Beach.B_LOCATIONS
        + CitizenApartments.CA_LOCATIONS
        + CitizenHousing.CH_LOCATIONS
        + CouncilBuilding.CB_LOCATIONS
        + CourtHouse.CHC_LOCATIONS
        + Danchi.D_LOCATIONS
        + DeepFactoryEntrance.DFE_LOCATIONS
        + DesolationCell.DC_LOCATIONS
        + DoomJazzYacht.DJY_LOCATIONS
        + Gardens.G_LOCATIONS
        + KHXWorkshop.KHX_LOCATIONS
        + MarshalBarracks.MB_LOCATIONS
        + MountainGorge.MG_LOCATIONS
        + MountainGorgeTunnel.MGT_LOCATIONS
        + OpulentZiggurat.OZ_LOCATIONS
        + ParadiseGates.PG_LOCATIONS
        + Pyramid.P_LOCATIONS
        + RealityFoldingDrive.RFD_LOCATIONS
        + SecretBunker.SB_LOCATIONS
        + SyndicateApartments.SA_LOCATIONS
        + SyndicateGraveyard.SG_LOCATIONS
        + SyndicateHQ.SHQ_LOCATIONS
    )

    if False:
        print("return {")
        print('    ["location_id_to_ingame_name"] = {')
        for loc in ALL_LOCATIONS:
            if loc.loc_type == "item":
                print(f'        [{loc.id}] = "{loc.ingame_name}",')
        print('    },')

        print('    ["ingame_name_to_location_id"] = {')
        for loc in ALL_LOCATIONS:
            if loc.loc_type == "item":
                print(f'        ["{loc.ingame_name}"] = {loc.id},')
        print('    },')
        print('}')

    return ALL_LOCATIONS
