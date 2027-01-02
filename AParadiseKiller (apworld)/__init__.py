from typing import ClassVar, Dict, Mapping, Any, TYPE_CHECKING

from BaseClasses import Tutorial, Item, ItemClassification as ItemClass
from worlds.AutoWorld import World, WebWorld

from .Options import ParadiseKillerOptions, OptionGroup
from .Groups import item_name_groups, location_name_groups

from .Items import ParadiseKillerItem
from . import Locations, Regions, Rules, Options

class ParadiseKillerWeb(WebWorld):
    theme = "jungle"
    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up Paradise Killer for Archipelago multiworld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["Caffeinated Moth"]
    )
    option_groups = [
        OptionGroup("Goal requirements", [
            Options.Goal,
            Options.NumberSodaCans,
            Options.NumberWhiskyBottles,
            Options.NumberRelationships,
            Options.MaxLevelRelationships
        ]),
        OptionGroup("Deathlink", [
            Options.DeathLink,
            Options.DeathLinkNoAccess
        ]),
        OptionGroup("Gameplay", [
            Options.EnableNebulaDrinks,
            Options.EnableWhiskyBottles,
            Options.EnableShinjiLocations,
            Options.EnableStarlightSkins,
            Options.EnableIslandMementos,
            Options.EnableMusicTracks,
            Options.EnableShrines,
            Options.EnableRecordings,
            Options.EnableRelationships
        ]),
        OptionGroup("Sphere Inhibitors", [
            Options.EnableSodaLicense,
            Options.EnableAlcoholLicense,
            Options.EnableDemonTranslator,
            Options.EnableMappingRequirement
        ]),
    ]


class ParadiseKillerWorld(World):
    game = "Paradise Killer"
    web = ParadiseKillerWeb()

    ut_can_gen_without_yaml = True
    glitches_item_name = "Glitched Logic"

    '''
    tracker_world: ClassVar[dict[str, Any]] = {
        "map_page_folder": "tracker",
        "external_pack_key": "ut_pack_path",
        "map_page_maps": "maps/maps.json",
        "map_page_locations": "locations/locations.json"
    }
    '''

    options_dataclass = ParadiseKillerOptions
    options: ParadiseKillerOptions

    item_name_to_id: ClassVar[Dict[str, int]] = Items.get_item_dict()
    item_id_to_name: ClassVar[Dict[int, str]] = {item_id: name for name, item_id in item_name_to_id.items()}
    #print(item_id_to_name)
    #print(item_name_to_id)
    
    location_name_to_id: ClassVar[Dict[str, int]] = Locations.get_location_dict()
    location_id_to_name: ClassVar[Dict[int, str]] = {location_id: name for name, location_id in location_name_to_id.items()}
    #print(location_id_to_name)
    #print(location_name_to_id)
    
    item_name_groups = item_name_groups
    location_name_groups = location_name_groups
    
    def create_regions(self) -> None:
        regions = Regions.create_regions(self, self.options)
        Locations.create_locations(self, regions, self.options)
        self.multiworld.regions.extend(regions.values())
    
    def create_item(self, name: str) -> Item:
        item_id = self.item_name_to_id[name]
        return ParadiseKillerItem(name, ItemClass.progression, item_id, self.player)

    def create_items(self) -> None:
        Items.populate_item_pool(self, self.options)

    def get_filler_item_name(self) -> str:
        return "Blood Crystal"

    def fill_slot_data(self) -> Mapping[str, Any]:
         return {
            "options": {
                "goal": self.options.goal.value,
                "number_nebula_drinks": self.options.number_nebula_drinks.value,
                "number_whisky_bottles": self.options.number_whisky_bottles.value,
                "death_link": self.options.death_link.value,
                "death_link_no_access": self.options.death_link_no_access.value,
                "enable_nebula_drinks": self.options.enable_nebula_drinks.value,
                "enable_whisky_bottles": self.options.enable_whisky_bottles.value,
                "enable_shinji_locations": self.options.enable_shinji_locations.value,
                "enable_starlight_skins": self.options.enable_starlight_skins.value,
                "enable_island_mementos": self.options.enable_island_mementos.value,
                "enable_music_tracks": self.options.enable_music_tracks.value,
                "enable_shrines": self.options.enable_shrines.value,
                "enable_recordings": self.options.enable_recordings.value,
                "enable_relationships": self.options.enable_relationships.value,
                "enable_alcohol_license": self.options.enable_alcohol_license.value,
                "enable_soda_license": self.options.enable_soda_license.value,
                "enable_demon_translator": self.options.enable_demon_translator.value,
                "enable_mapping_requirements": self.options.enable_mapping_requirements.value,
            },
            "removed_relics": self.removed_relics,
            "apworld_version": [0,1,0]
        }

    def set_rules(self) -> None:
        Rules.set_rules(self.multiworld, self, self.player, self.options)



    # Code from the Universal Tracker github repository for yaml-less generation.
    @staticmethod
    def interpret_slot_data(slot_data: dict[str, Any]) -> dict[str, Any]:
        # Trigger a regen in UT
        return slot_data

    def generate_early(self) -> None:
        re_gen_passthrough = getattr(self.multiworld, "re_gen_passthrough", {})
        if re_gen_passthrough and self.game in re_gen_passthrough:
            # Get the passed through slot data from the real generation
            slot_data: dict[str, Any] = re_gen_passthrough[self.game]
            slot_options: dict[str, Any] = slot_data.get("options", {})
            
            # Set all your options here instead of getting them from the yaml
            for key, value in slot_options.items():
                opt: Optional[Option] = getattr(self.options, key, None)
                if opt is not None:
                    # You can also set .value directly but that won't work if you have OptionSets
                    setattr(self.options, key, opt.from_any(value))

        match self.options.goal.value:
            case self.options.goal.option_lady_soda_dies:
                self.options.enable_nebula_drinks.value = 1
            case self.options.goal.option_lady_whisky_dies:
                self.options.enable_whisky_bottles.value = 1
    