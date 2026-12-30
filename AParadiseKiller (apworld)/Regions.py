from typing import Callable, Optional, Dict

from BaseClasses import Region, Entrance
from rule_builder.rules import Has, CanReachRegion, True_, Rule
from . import ParadiseKillerOptions
from . import Items

from .ItemLists.Keys import *
from .ItemLists.Upgrades import *

from .Rules import GlitchedLogic


def create_regions(world, options: ParadiseKillerOptions):
    regions: Dict[str, Region] = {
        "Menu": Region("Menu", world.player, world.multiworld),
        "Agri Fields": Region("Agri Fields", world.player, world.multiworld),
        "Beach": Region("Beach", world.player, world.multiworld),
        "Citizen Apartments": Region("Citizen Apartments", world.player, world.multiworld),
        "Citizen Housing": Region("Citizen Housing", world.player, world.multiworld),
        "Council Building": Region("Council Building", world.player, world.multiworld),
        "Court House": Region("Court House", world.player, world.multiworld),
        "Danchi": Region("Danchi", world.player, world.multiworld),
        "Dead Zone": Region("Dead Zone", world.player, world.multiworld),
        "Dead Zone Tunnel": Region("Dead Zone Tunnel", world.player, world.multiworld),
        "Deep Factory Entrance": Region("Deep Factory Entrance", world.player, world.multiworld),
        "Desolation Cell": Region("Desolation Cell", world.player, world.multiworld),
        "Doom Jazz's Yacht": Region("Doom Jazz's Yacht", world.player, world.multiworld),
        "Gardens": Region("Gardens", world.player, world.multiworld),
        "Idle Lands": Region("Idle Lands", world.player, world.multiworld),
        "K. HX's Workshop": Region("K. HX's Workshop", world.player, world.multiworld),
        "Marshal Barracks": Region("Marshal Barracks", world.player, world.multiworld),
        "Mountain Gorge": Region("Mountain Gorge", world.player, world.multiworld),
        "Mountain Gorge Tunnel": Region("Mountain Gorge Tunnel", world.player, world.multiworld),
        "Opulent Ziggurat": Region("Opulent Ziggurat", world.player, world.multiworld),
        "Paradise Gates": Region("Paradise Gates", world.player, world.multiworld),
        "Pyramid": Region("Pyramid", world.player, world.multiworld),
        "Reality Folding Drive": Region("Reality Folding Drive", world.player, world.multiworld),
        "Secret Bunker": Region("Secret Bunker", world.player, world.multiworld),
        "Secret Corridor": Region("Secret Corridor", world.player, world.multiworld),
        "Space": Region("Space", world.player, world.multiworld),
        "Syndicate Apartments": Region("Syndicate Apartments", world.player, world.multiworld),
        "Syndicate Graveyard": Region("Syndicate Graveyard", world.player, world.multiworld),
        "Syndicate HQ": Region("Syndicate HQ", world.player, world.multiworld),
    }

    world.create_entrance(regions["Menu"], regions["Idle Lands"], rule=None)

    # From 'Beach'
    world.create_entrance(
        regions["Beach"],
        regions["Agri Fields"],
        rule=(
            Has("Farming Supplies (unlock the Agri Fields area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Beach"],
        regions["Citizen Housing"],
        rule=(
            Has("House Key (unlock the Citizen Housing area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Beach"],
        regions["Danchi"],
        rule=(
            Has("Fishing Rod (unlock the Danchi area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Citizen Apartments'
    world.create_entrance(
        regions["Citizen Apartments"],
        regions["Citizen Housing"],
        rule=(
            Has("House Key (unlock the Citizen Housing area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Citizen Apartments"],
        regions["Danchi"],
        rule=(
            Has("Fishing Rod (unlock the Danchi area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Citizen Apartments"],
        regions["Desolation Cell"],
        rule=(
            Has("Prison Pass (unlock the Desolation Cell area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & (Has("Starlight Upgrade: Goat")),
    )
    world.create_entrance(
        regions["Citizen Apartments"],
        regions["Gardens"],
        rule=(
            Has("Gardening Supplies (unlock the Gardens area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Citizen Apartments"],
        regions["Syndicate Apartments"],
        rule=(
            Has("Master Key (unlock the Syndicate Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Citizen Housing'
    world.create_entrance(
        regions["Citizen Housing"],
        regions["Beach"],
        rule=(
            Has("Beach Towel (unlock the Beach area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Citizen Housing"],
        regions["Danchi"],
        rule=(
            Has("Fishing Rod (unlock the Danchi area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Citizen Housing"],
        regions["Citizen Apartments"],
        rule=(
            Has("Apartement Key (unlock the Citizen Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Citizen Housing"],
        regions["Mountain Gorge"],
        rule=(
            Has("Goat, no not that goat (unlock the Mountain Gorge area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Citizen Housing"],
        regions["Mountain Gorge Tunnel"],
        rule=Has("Starlight Upgrade: Cosmos"),
    )
    world.create_entrance(
        regions["Citizen Housing"],
        regions["Dead Zone"],
        rule=(
            Has("Gas Mask (unlock the Dead Zone area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("Starlight Upgrade: Pyramids")
        & Has("Starlight Upgrade: Cosmos"),
    )
    world.create_entrance(
        regions["Citizen Housing"],
        regions["Dead Zone Tunnel"],
        rule=(Has("LLD Upgrade: Double Jump") | Has("LLD Upgrade: Air Dash")) | (GlitchedLogic()),
    )

    # From 'Council Building'
    world.create_entrance(
        regions["Council Building"],
        regions["Doom Jazz's Yacht"],
        rule=(
            Has("Yacht License (unlock the Doom Jazz's Yacht area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Council Building"],
        regions["Gardens"],
        rule=(
            Has("Gardening Supplies (unlock the Gardens area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Council Building"],
        regions["Space"],
        rule=(Has("Space Helmet")),
    )
    world.create_entrance(
        regions["Council Building"],
        regions["Syndicate HQ"],
        rule=(
            Has("Control Room Access (unlock the Syndicate HQ area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Court House'
    world.create_entrance(
        regions["Court House"],
        regions["Deep Factory Entrance"],
        rule=(
            Has("Employee Card (unlock the Deep Factory Entrance area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Court House"],
        regions["Mountain Gorge"],
        rule=(
            Has("Goat, no not that goat (unlock the Mountain Gorge area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Court House"],
        regions["Marshal Barracks"],
        rule=(
            Has("Ensignia (unlock the Marshal Barracks area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Court House"],
        regions["Syndicate HQ"],
        rule=(
            Has("Control Room Access (unlock the Syndicate HQ area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Court House"],
        regions["Doom Jazz's Yacht"],
        rule=(
            Has("Yacht License (unlock the Doom Jazz's Yacht area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & GlitchedLogic(),
    )

    # From 'Danchi'
    world.create_entrance(
        regions["Danchi"],
        regions["Beach"],
        rule=(
            Has("Beach Towel (unlock the Beach area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Danchi"],
        regions["Citizen Apartments"],
        rule=(
            Has("Apartement Key (unlock the Citizen Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Danchi"],
        regions["Citizen Housing"],
        rule=(
            Has("House Key (unlock the Citizen Housing area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Dead Zone'
    world.create_entrance(
        regions["Dead Zone"],
        regions["Citizen Housing"],
        rule=(
            Has("House Key (unlock the Citizen Housing area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Dead Zone"],
        regions["Dead Zone Tunnel"],
        rule=None,
    )

    # From 'Dead Zone Tunnel'
    world.create_entrance(
        regions["Dead Zone Tunnel"],
        regions["Dead Zone"],
        rule=(
            Has("Gas Mask (unlock the Dead Zone area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Dead Zone Tunnel"],
        regions["Citizen Housing"],
        rule=(
            Has("House Key (unlock the Citizen Housing area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("Starlight Upgrade: Pyramids")
        & Has("Starlight Upgrade: Cosmos"),
    )

    # From 'Deep Factory Entrance'
    world.create_entrance(
        regions["Deep Factory Entrance"],
        regions["Court House"],
        rule=(
            Has("Letter of Jury Duty (unlock the Court House area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("LLD Upgrade: Air Dash"),
    )
    world.create_entrance(
        regions["Deep Factory Entrance"],
        regions["Mountain Gorge"],
        rule=(
            Has("Goat, no not that goat (unlock the Mountain Gorge area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Deep Factory Entrance"],
        regions["Reality Folding Drive"],
        rule=(
            Has("Hard Hat (unlock the Reality Folding Drive area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Deep Factory Entrance"],
        regions["Doom Jazz's Yacht"],
        rule=(
            Has("Yacht License (unlock the Doom Jazz's Yacht area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & (GlitchedLogic() | (Has("LLD Upgrade: Double Jump") & Has("LLD Upgrade: Air Dash"))),
    )

    # From 'Desolation Cell'
    world.create_entrance(
        regions["Desolation Cell"],
        regions["Citizen Apartments"],
        rule=(
            Has("Apartement Key (unlock the Citizen Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("Starlight Upgrade: Goat"),
    )

    # From 'Doom Jazz's Yacht'
    world.create_entrance(
        regions["Doom Jazz's Yacht"],
        regions["Pyramid"],
        rule=(
            Has("Jetsky (unlock the Pyramid area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Doom Jazz's Yacht"],
        regions["Syndicate HQ"],
        rule=(
            Has("Control Room Access (unlock the Syndicate HQ area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Doom Jazz's Yacht"],
        regions["Deep Factory Entrance"],
        rule=(
            Has("Employee Card (unlock the Deep Factory Entrance area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("LLD Upgrade: Double Jump")
        & Has("LLD Upgrade: Air Dash"),
    )

    # From 'Gardens'
    world.create_entrance(
        regions["Gardens"],
        regions["Syndicate HQ"],
        rule=(
            Has("Control Room Access (unlock the Syndicate HQ area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Gardens"],
        regions["Syndicate Apartments"],
        rule=(
            Has("Master Key (unlock the Syndicate Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Gardens"],
        regions["Citizen Apartments"],
        rule=(
            Has("Apartement Key (unlock the Citizen Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Idle Lands'
    world.create_entrance(
        regions["Idle Lands"],
        regions["Paradise Gates"],
        rule=(
            Has("The Great Key (unlock the Paradise Gates area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("Starlight Upgrade: Goat"),
    )

    # From 'K. HX's Workshop'
    world.create_entrance(
        regions["K. HX's Workshop"],
        regions["Mountain Gorge"],
        rule=(
            Has("Goat, no not that goat (unlock the Mountain Gorge area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["K. HX's Workshop"],
        regions["Agri Fields"],
        rule=(
            Has("Farming Supplies (unlock the Agri Fields area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["K. HX's Workshop"],
        regions["Beach"],
        rule=(
            Has("Beach Towel (unlock the Beach area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Marshal Barracks'
    world.create_entrance(
        regions["Marshal Barracks"],
        regions["Mountain Gorge"],
        rule=(
            Has("Goat, no not that goat (unlock the Mountain Gorge area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Marshal Barracks"],
        regions["Court House"],
        rule=(
            Has("Letter of Jury Duty (unlock the Court House area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Marshal Barracks"],
        regions["Syndicate HQ"],
        rule=(
            Has("Control Room Access (unlock the Syndicate HQ area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Marshal Barracks"],
        regions["Citizen Housing"],
        rule=(
            Has("House Key (unlock the Citizen Housing area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Marshal Barracks"],
        regions["Citizen Apartments"],
        rule=(
            Has("Apartement Key (unlock the Citizen Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Marshal Barracks"],
        regions["Syndicate Apartments"],
        rule=(
            Has("Master Key (unlock the Syndicate Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Mountain Gorge'
    world.create_entrance(
        regions["Mountain Gorge"],
        regions["Court House"],
        rule=(
            Has("Letter of Jury Duty (unlock the Court House area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Mountain Gorge"],
        regions["Deep Factory Entrance"],
        rule=(
            Has("Employee Card (unlock the Deep Factory Entrance area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Mountain Gorge"],
        regions["Opulent Ziggurat"],
        rule=(
            Has("Holy Scriptures (unlock the Opulent Ziggurat area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Mountain Gorge"],
        regions["K. HX's Workshop"],
        rule=(
            Has("HX's Spare Keys (unlock the K. HX's Workshop area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Mountain Gorge"],
        regions["Citizen Housing"],
        rule=(
            Has("House Key (unlock the Citizen Housing area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Mountain Gorge Tunnel'
    world.create_entrance(
        regions["Mountain Gorge Tunnel"],
        regions["Citizen Housing"],
        rule=(
            Has("House Key (unlock the Citizen Housing area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("Starlight Upgrade: Cosmos"),
    )
    world.create_entrance(
        regions["Mountain Gorge Tunnel"],
        regions["Reality Folding Drive"],
        rule=(
            Has("Hard Hat (unlock the Reality Folding Drive area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("Starlight Upgrade: Cosmos"),
    )

    # From 'Opulent Ziggurat'
    world.create_entrance(
        regions["Opulent Ziggurat"],
        regions["Mountain Gorge"],
        rule=(
            Has("Goat, no not that goat (unlock the Mountain Gorge area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Opulent Ziggurat"],
        regions["Dead Zone"],
        rule=(
            Has("Gas Mask (unlock the Dead Zone area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Opulent Ziggurat"],
        regions["Syndicate Graveyard"],
        rule=(
            Has("Syndicate Tear (unlock the Syndicate Graveyard area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Paradise Gates'
    world.create_entrance(
        regions["Paradise Gates"],
        regions["Court House"],
        rule=(
            Has("Letter of Jury Duty (unlock the Court House area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Pyramid'
    world.create_entrance(
        regions["Pyramid"],
        regions["Doom Jazz's Yacht"],
        rule=(
            Has("Yacht License (unlock the Doom Jazz's Yacht area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Reality Folding Drive'
    world.create_entrance(
        regions["Reality Folding Drive"],
        regions["Mountain Gorge Tunnel"],
        rule=Has("Starlight Upgrade: Cosmos"),
    )
    world.create_entrance(
        regions["Reality Folding Drive"],
        regions["Agri Fields"],
        rule=(
            Has("Farming Supplies (unlock the Agri Fields area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Reality Folding Drive"],
        regions["Deep Factory Entrance"],
        rule=(
            Has("Employee Card (unlock the Deep Factory Entrance area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Secret Bunker'
    world.create_entrance(
        regions["Secret Bunker"],
        regions["Syndicate Graveyard"],
        rule=(
            Has("Syndicate Tear (unlock the Syndicate Graveyard area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Secret Bunker"],
        regions["Secret Corridor"],
        rule=Has("Corridor Key"),
    )

    # From 'Secret Corridor'
    world.create_entrance(
        regions["Secret Corridor"],
        regions["Secret Bunker"],
        rule=Has("Corridor Key"),
    )
    world.create_entrance(
        regions["Secret Corridor"],
        regions["Council Building"],
        rule=(
            Has("Syndicate Pamphlet (unlock the Council Building area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Secret Corridor"],
        regions["Syndicate Apartments"],
        rule=(
            Has("Master Key (unlock the Syndicate Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Space'
    world.create_entrance(
        regions["Space"],
        regions["Council Building"],
        rule=(
            Has("Syndicate Pamphlet (unlock the Council Building area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Syndicate Apartments'
    world.create_entrance(
        regions["Syndicate Apartments"],
        regions["Gardens"],
        rule=(
            Has("Gardening Supplies (unlock the Gardens area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Syndicate Apartments"],
        regions["Citizen Apartments"],
        rule=(
            Has("Apartement Key (unlock the Citizen Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    # From 'Syndicate Graveyard'
    world.create_entrance(
        regions["Syndicate Graveyard"],
        regions["Opulent Ziggurat"],
        rule=(
            Has("Holy Scriptures (unlock the Opulent Ziggurat area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Syndicate Graveyard"],
        regions["Secret Bunker"],
        rule=Has("Pile Bunker Gauntlets"),
    )

    # From 'Syndicate HQ'
    world.create_entrance(
        regions["Syndicate HQ"],
        regions["Doom Jazz's Yacht"],
        rule=(
            Has("Yacht License (unlock the Doom Jazz's Yacht area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Syndicate HQ"],
        regions["Council Building"],
        rule=(
            Has("Syndicate Pamphlet (unlock the Council Building area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Syndicate HQ"],
        regions["Gardens"],
        rule=(
            Has("Gardening Supplies (unlock the Gardens area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Syndicate HQ"],
        regions["Syndicate Apartments"],
        rule=(
            Has("Master Key (unlock the Syndicate Apartments area)")
            if world.options.enable_mapping_requirements
            else True_()
        )
        & Has("LLD Upgrade: Air Dash")
        & GlitchedLogic(),
    )
    world.create_entrance(
        regions["Syndicate HQ"],
        regions["Marshal Barracks"],
        rule=(
            Has("Ensignia (unlock the Marshal Barracks area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )
    world.create_entrance(
        regions["Syndicate HQ"],
        regions["Court House"],
        rule=(
            Has("Letter of Jury Duty (unlock the Court House area)")
            if world.options.enable_mapping_requirements
            else True_()
        ),
    )

    return regions
