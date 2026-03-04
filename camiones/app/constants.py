# ============================================================
# constants.py — Global constants for the simulator
# ============================================================

# Colors assigned to each delivery zone
ZONE_COLORS = {
    "North":   "#4169E1",   # Royal blue
    "South":   "#DC143C",   # Crimson
    "Center":  "#32CD32",   # Lime green
    "East":    "#0040FF",   # Gold
    "West":    "#9370DB",   # Medium purple
}

# ── Canvas dimensions / stack visualization ──────────────────
STACK_WIDTH        = 120   # Width of each package rectangle (px)
MAX_STACK_HEIGHT   = 500   # Maximum height of each stack canvas (px)
PACKAGE_HEIGHT     = 44    # Height of each package rectangle (px)
MARGIN             = 10    # Bottom margin inside canvas (px)
PACKAGE_SPACING    = 5     # Vertical spacing between packages (px)

# ── Interface color palette ──────────────────────────────────
APP_BG_COLOR       = "#1A1A2E"   # Dark blue-navy background
PANEL_BG_COLOR     = "#16213E"   # Side panel background
PRIMARY_ACCENT     = "#E94560"   # Neon red for main buttons
SECONDARY_ACCENT   = "#0F3460"   # Dark blue for secondary buttons
TEXT_COLOR         = "#EAEAEA"   # Light text
CANVAS_BG_COLOR    = "#0D1B2A"   # Background of each stack canvas
STACK_TITLE_COLOR  = "#A8DADC"   # Color of stack title

# ── Typography ────────────────────────────────────────────────
TITLE_FONT      = ("Courier New", 15, "bold")
SUBTITLE_FONT   = ("Courier New", 11, "bold")
NORMAL_FONT     = ("Courier New", 10)
PACKAGE_FONT    = ("Courier New", 9, "bold")
STATUS_FONT     = ("Courier New", 10, "italic")
