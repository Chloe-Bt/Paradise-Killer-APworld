from dataclasses import dataclass, field
from typing import Callable



@dataclass(frozen=True)
class LocationData:
    id: int
    name: str

    # Optional metadata
    region: str = "Marshal Barracks"

    # YAML/settings requirements
    enabled_if: Callable | None = None

    # Archipelago access rule
    rule: Callable | None = None

    # Optional categorization tags
    tags: set[str] = field(default_factory=set)



# Marshal Barracks Locations
MB_LOCATIONS = [
    LocationData(
        id = 1501,
        name = "Marshal Barracks: Carving (New Night)",
        enabled_if = lambda options: options.enable_shrines,
        tags = {"Carving"},
    ),
]

MB_ID_TO_NAME = {
    loc.id: loc.name
    for loc in MB_LOCATIONS
}

MB_NAME_TO_ID = {
    loc.name: loc.id
    for loc in MB_LOCATIONS
}