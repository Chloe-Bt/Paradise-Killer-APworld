from BaseClasses import MultiWorld, CollectionState
from dataclasses import dataclass
from typing import TYPE_CHECKING, override, Callable

from .Options import ParadiseKillerOptions
from ..generic.Rules import add_rule

from rule_builder.rules import Rule, Has, OptionFilter
from .Options import *

def set_rules(multiworld: MultiWorld, world, player: int, options: ParadiseKillerOptions):
    set_goal(multiworld, world, player, options)


def set_goal(multiworld: MultiWorld, world, player: int, options: ParadiseKillerOptions):
    match options.goal.value:
        case options.goal.option_lady_soda_dies:
            multiworld.completion_condition[player] = lambda state: (
                state.count_group_unique("Nebula Soda Drinks", player)
                >= options.number_nebula_drinks.value
            )
        case options.goal.option_lady_whisky_dies:
            multiworld.completion_condition[player] = lambda state: (
                state.count_group_unique("Whisky Bottles", player)
                >= options.number_whisky_bottles.value
            )
        case options.goal.option_lady_love_dies:
            multiworld.completion_condition[player] = lambda state: has_required_relationships(
                state, world, player
            )


def has_required_relationships(state, world, player):
    count = 0

    required_count = world.options.number_max_relationships.value
    required_level = world.options.max_lvl_relationship.value

    relationship_items = [
        "Progressive Grand Marshal Akiko 14 Relationship",
        "Progressive Carmelina Silence Relationship",
        "Progressive Crimson Acid Relationship",
        "Progressive Henry Division Relationship",
        "Progressive Lydia Day Break Relationship",
        "Progressive Doctor Doom Jazz Relationship",
        "Progressive Sam Day Break Relationship",
        "Progressive The Witness To The End Relationship",
        "Progressive Yuri Night Relationship",
        "Progressive One Last Kiss Relationship",
    ]

    for item in relationship_items:
        if state.count(item, player) >= required_level:
            count += 1

    return count >= required_count


soda_license_rule = Has("Soda License (unlock ability to buy soda cans)") | OptionFilter(EnableSodaLicense, False)
alcohol_license_rule = Has("Alcohol License (unlock ability to get whisky bottles)") | OptionFilter(EnableAlcoholLicense, False)
demon_translator_rule = Has("Demon Translator (unlocks Shinji locations)") | OptionFilter(EnableDemonTranslator, False)


# I am gonna be honest here, I do not know exactly what this piece of code does.
# I adapted it from the Funi Racoon Game archipelago and it appears to be working :).
@dataclass
class GlitchedLogic(Rule["ParadiseKillerWorld"], game="Paradise Killer"):
    class Resolved(Rule.Resolved):
        glitches_item_name: str
        player: int
        skip_cache = True

        @override
        def _evaluate(self, state: CollectionState) -> bool:
            return state.has(self.glitches_item_name, self.player)

        @override
        def item_dependencies(self):
            return {self.glitches_item_name: {id(self)}}

    @override
    def _instantiate(self, world: "ParadiseKillerWorld") -> "GlitchedLogic.Resolved":
        return GlitchedLogic.Resolved(
            glitches_item_name=world.glitches_item_name,
            player=world.player,
        )
