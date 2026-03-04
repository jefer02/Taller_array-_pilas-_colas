# ============================================================
# data.py — Example data: packages and delivery route stops
# ============================================================

from .constants import ZONE_COLORS

# List of stops in the order of the truck's route
STOPS_EXAMPLE = ["A", "B", "C", "D", "E", "F", "G", "H"]

# 22 example packages distributed among the 5 zones
PACKAGES_LIST_EXAMPLE = [
    {"id": "PKG-01", "destination": "A", "zone": "North",  "color": ZONE_COLORS["North"]},
    {"id": "PKG-02", "destination": "C", "zone": "South",    "color": ZONE_COLORS["South"]},
    {"id": "PKG-03", "destination": "E", "zone": "Center", "color": ZONE_COLORS["Center"]},
    {"id": "PKG-04", "destination": "B", "zone": "East",   "color": ZONE_COLORS["East"]},
    {"id": "PKG-05", "destination": "G", "zone": "West",  "color": ZONE_COLORS["West"]},
    {"id": "PKG-06", "destination": "A", "zone": "North",  "color": ZONE_COLORS["North"]},
    {"id": "PKG-07", "destination": "D", "zone": "South",    "color": ZONE_COLORS["South"]},
    {"id": "PKG-08", "destination": "F", "zone": "Center", "color": ZONE_COLORS["Center"]},
    {"id": "PKG-09", "destination": "H", "zone": "East",   "color": ZONE_COLORS["East"]},
    {"id": "PKG-10", "destination": "B", "zone": "West",  "color": ZONE_COLORS["West"]},
    {"id": "PKG-11", "destination": "C", "zone": "North",  "color": ZONE_COLORS["North"]},
    {"id": "PKG-12", "destination": "E", "zone": "South",    "color": ZONE_COLORS["South"]},
    {"id": "PKG-13", "destination": "G", "zone": "Center", "color": ZONE_COLORS["Center"]},
    {"id": "PKG-14", "destination": "D", "zone": "East",   "color": ZONE_COLORS["East"]},
    {"id": "PKG-15", "destination": "H", "zone": "West",  "color": ZONE_COLORS["West"]},
    {"id": "PKG-16", "destination": "A", "zone": "South",    "color": ZONE_COLORS["South"]},
    {"id": "PKG-17", "destination": "F", "zone": "North",  "color": ZONE_COLORS["North"]},
    {"id": "PKG-18", "destination": "B", "zone": "Center", "color": ZONE_COLORS["Center"]},
    {"id": "PKG-19", "destination": "C", "zone": "West",  "color": ZONE_COLORS["West"]},
    {"id": "PKG-20", "destination": "G", "zone": "East",   "color": ZONE_COLORS["East"]},
    {"id": "PKG-21", "destination": "D", "zone": "North",  "color": ZONE_COLORS["North"]},
    {"id": "PKG-22", "destination": "H", "zone": "South",    "color": ZONE_COLORS["South"]},
]
