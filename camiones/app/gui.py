# ============================================================
# gui.py — Tkinter Interface for Multi-Pile LIFO Simulator
# ============================================================

import tkinter as tk
from tkinter import ttk

from .truck import TruckMultiPile
from . import data
from .constants import (
    STACK_WIDTH, MAX_STACK_HEIGHT, PACKAGE_HEIGHT, MARGIN, PACKAGE_SPACING,
    APP_BG_COLOR, PANEL_BG_COLOR, PRIMARY_ACCENT, SECONDARY_ACCENT,
    TEXT_COLOR, CANVAS_BG_COLOR, STACK_TITLE_COLOR,
    TITLE_FONT, SUBTITLE_FONT, NORMAL_FONT, PACKAGE_FONT, STATUS_FONT,
    ZONE_COLORS,
)


class App(tk.Tk):
    """
    Main window of the Multi-Pile LIFO delivery simulator.
    
    Layout:
      ┌─────────────────┬──────────────────────────────────────┐
      │ Control Panel   │    Visualization of 4 stacks         │
      │ (grid)          │    (canvases in pack)                │
      └─────────────────┴──────────────────────────────────────┘
    """

    def __init__(self):
        super().__init__()

        # ── Window configuration ──────────────────────────────
        self.title("🚚  Multi-Pile LIFO Truck Simulator")
        self.configure(bg=APP_BG_COLOR)
        self.resizable(True, True)

        # ── Business model ────────────────────────────────────
        self.truck = TruckMultiPile(num_stacks=4)

        # ── UI construction ───────────────────────────────────
        self._build_ui()
        self.draw_stacks()

        # Center window after drawing
        self.update_idletasks()
        self._center_window()

    # ==========================================================
    # INTERFACE CONSTRUCTION
    # ==========================================================

    def _build_ui(self):
        """Creates all widgets and organizes them in the window."""

        # ── Main title ────────────────────────────────────────
        tk.Label(
            self,
            text="🚚  MULTI-PILE LIFO SIMULATOR",
            font=("Courier New", 16, "bold"),
            bg=APP_BG_COLOR,
            fg=PRIMARY_ACCENT,
            pady=8,
        ).pack(side=tk.TOP, fill=tk.X)

        tk.Label(
            self,
            text="Delivery truck logistics · 4 independent stacks by zone",
            font=STATUS_FONT,
            bg=APP_BG_COLOR,
            fg="#888888",
        ).pack(side=tk.TOP)

        # ── Separator ─────────────────────────────────────────
        ttk.Separator(self, orient="horizontal").pack(fill=tk.X, padx=10, pady=4)

        # ── Main container (left panel + right canvas) ────────
        container = tk.Frame(self, bg=APP_BG_COLOR)
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=6)

        self._build_control_panel(container)
        self._build_stacks_panel(container)

    def _build_control_panel(self, parent):
        """Left panel: controls in grid."""

        panel = tk.Frame(
            parent,
            bg=PANEL_BG_COLOR,
            bd=1,
            relief=tk.RIDGE,
            padx=12,
            pady=12,
            width=220,
        )
        panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        panel.pack_propagate(False)  # Fix width

        # ── Panel title ───────────────────────────────────────
        tk.Label(
            panel,
            text="CONTROL PANEL",
            font=SUBTITLE_FONT,
            bg=PANEL_BG_COLOR,
            fg=STACK_TITLE_COLOR,
        ).grid(row=0, column=0, columnspan=2, pady=(0, 10), sticky="ew")

        # ── Section: Load ─────────────────────────────────────
        tk.Label(
            panel,
            text="— LOAD —",
            font=NORMAL_FONT,
            bg=PANEL_BG_COLOR,
            fg="#666688",
        ).grid(row=1, column=0, columnspan=2, sticky="ew", pady=(6, 2))

        # Load all button
        self._btn(panel, "📦  Load all packages", self.load_all, SECONDARY_ACCENT
                  ).grid(row=2, column=0, columnspan=2, sticky="ew", ipady=4, pady=3)

        # ── Section: Delivery ─────────────────────────────────
        tk.Label(
            panel,
            text="— DELIVERY —",
            font=NORMAL_FONT,
            bg=PANEL_BG_COLOR,
            fg="#666688",
        ).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(10, 2))

        tk.Label(
            panel,
            text="Stop:",
            font=NORMAL_FONT,
            bg=PANEL_BG_COLOR,
            fg=TEXT_COLOR,
        ).grid(row=4, column=0, sticky="w")

        # Stops combobox
        self.combo_stops = ttk.Combobox(
            panel,
            values=data.STOPS_EXAMPLE,
            state="readonly",
            width=8,
            font=NORMAL_FONT,
        )
        self.combo_stops.set(data.STOPS_EXAMPLE[0])
        self.combo_stops.grid(row=4, column=1, sticky="ew", padx=(4, 0))

        self._btn(panel, "🏠  Deliver at stop", self.deliver, PRIMARY_ACCENT
                  ).grid(row=5, column=0, columnspan=2, sticky="ew", ipady=4, pady=(6, 2))

        # ── Last operation status ─────────────────────────────
        ttk.Separator(panel, orient="horizontal").grid(
            row=6, column=0, columnspan=2, sticky="ew", pady=8
        )

        tk.Label(
            panel,
            text="LAST OPERATION",
            font=NORMAL_FONT,
            bg=PANEL_BG_COLOR,
            fg="#666688",
        ).grid(row=7, column=0, columnspan=2, sticky="ew")

        self.lbl_status = tk.Label(
            panel,
            text="—",
            font=STATUS_FONT,
            bg=PANEL_BG_COLOR,
            fg=TEXT_COLOR,
            wraplength=196,
            justify=tk.LEFT,
        )
        self.lbl_status.grid(row=8, column=0, columnspan=2, sticky="ew", pady=4)

        # ── Statistics ────────────────────────────────────────
        ttk.Separator(panel, orient="horizontal").grid(
            row=9, column=0, columnspan=2, sticky="ew", pady=8
        )

        tk.Label(
            panel,
            text="STATISTICS",
            font=NORMAL_FONT,
            bg=PANEL_BG_COLOR,
            fg="#666688",
        ).grid(row=10, column=0, columnspan=2, sticky="ew")

        # Packages in truck
        tk.Label(panel, text="Packages:", font=NORMAL_FONT,
                 bg=PANEL_BG_COLOR, fg=TEXT_COLOR
                 ).grid(row=11, column=0, sticky="w", pady=2)
        self.lbl_packages = tk.Label(
            panel, text="0", font=("Courier New", 11, "bold"),
            bg=PANEL_BG_COLOR, fg="#FFD700"
        )
        self.lbl_packages.grid(row=11, column=1, sticky="e")

        # Reorderings
        tk.Label(panel, text="Reorderings:", font=NORMAL_FONT,
                 bg=PANEL_BG_COLOR, fg=TEXT_COLOR
                 ).grid(row=12, column=0, sticky="w", pady=2)
        self.lbl_reorder = tk.Label(
            panel, text="0", font=("Courier New", 11, "bold"),
            bg=PANEL_BG_COLOR, fg=PRIMARY_ACCENT
        )
        self.lbl_reorder.grid(row=12, column=1, sticky="e")

        # ── Zone legend ───────────────────────────────────────
        ttk.Separator(panel, orient="horizontal").grid(
            row=13, column=0, columnspan=2, sticky="ew", pady=8
        )
        tk.Label(panel, text="ZONES", font=NORMAL_FONT,
                 bg=PANEL_BG_COLOR, fg="#666688"
                 ).grid(row=14, column=0, columnspan=2, sticky="ew")

        for i, (zone, color) in enumerate(ZONE_COLORS.items()):
            row = 15 + i
            # Color square
            canvas_legend = tk.Canvas(
                panel, width=14, height=14, bg=PANEL_BG_COLOR,
                highlightthickness=0
            )
            canvas_legend.create_rectangle(1, 1, 13, 13, fill=color, outline="white")
            canvas_legend.grid(row=row, column=0, sticky="w", padx=(0, 4))
            tk.Label(panel, text=zone, font=NORMAL_FONT,
                     bg=PANEL_BG_COLOR, fg=TEXT_COLOR
                     ).grid(row=row, column=1, sticky="w")

        # ── Reset button ──────────────────────────────────────
        ttk.Separator(panel, orient="horizontal").grid(
            row=21, column=0, columnspan=2, sticky="ew", pady=10
        )
        self._btn(panel, "🔄  Reset simulation", self.reset, "#444466"
                  ).grid(row=22, column=0, columnspan=2, sticky="ew", ipady=4)

        # Configure panel grid columns
        panel.columnconfigure(0, weight=1)
        panel.columnconfigure(1, weight=1)

    def _build_stacks_panel(self, parent):
        """Right panel: 4 stack canvases aligned horizontally."""

        frame_stacks = tk.Frame(parent, bg=APP_BG_COLOR)
        frame_stacks.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Section title
        tk.Label(
            frame_stacks,
            text="TRUCK WAREHOUSE — 4 INDEPENDENT LIFO STACKS",
            font=SUBTITLE_FONT,
            bg=APP_BG_COLOR,
            fg=STACK_TITLE_COLOR,
        ).pack(pady=(0, 6))

        # Container for 4 canvases + labels
        frame_canvases = tk.Frame(frame_stacks, bg=APP_BG_COLOR)
        frame_canvases.pack(fill=tk.BOTH, expand=True)

        self.canvases = []

        for i in range(4):
            # Individual frame for each stack (label + canvas)
            frame_stack = tk.Frame(frame_canvases, bg=APP_BG_COLOR)
            frame_stack.pack(side=tk.LEFT, padx=6, fill=tk.Y)

            # Label with stack number
            tk.Label(
                frame_stack,
                text=f"STACK  {i + 1}",
                font=SUBTITLE_FONT,
                bg=APP_BG_COLOR,
                fg=STACK_TITLE_COLOR,
            ).pack(pady=(0, 2))

            # Stack canvas
            canvas = tk.Canvas(
                frame_stack,
                width=STACK_WIDTH + 20,
                height=MAX_STACK_HEIGHT + 20,
                bg=CANVAS_BG_COLOR,
                relief=tk.SUNKEN,
                bd=2,
                highlightbackground="#2A2A5A",
                highlightthickness=1,
            )
            canvas.pack()
            self.canvases.append(canvas)

            # Count label below canvas
            lbl = tk.Label(
                frame_stack,
                text="0 packages",
                font=NORMAL_FONT,
                bg=APP_BG_COLOR,
                fg="#888888",
            )
            lbl.pack(pady=2)
            # Save reference for later update
            canvas.lbl_count = lbl

    # ==========================================================
    # STACK DRAWING
    # ==========================================================

    def draw_stacks(self):
        """
        Redraws the 4 canvases with the current state of the truck.
        Packages are displayed from bottom (base) to top (top).
        """
        status = self.truck.get_visual_status()  # list of lists [base → top]

        for i, canvas in enumerate(self.canvases):
            canvas.delete("all")
            stack = status[i]

            # Decorative background: guide lines
            for y in range(0, MAX_STACK_HEIGHT + 20, 40):
                canvas.create_line(
                    0, y, STACK_WIDTH + 20, y,
                    fill="#1A1A3A", width=1
                )

            # "Floor" line
            canvas.create_line(
                5, MAX_STACK_HEIGHT + 10,
                STACK_WIDTH + 15, MAX_STACK_HEIGHT + 10,
                fill="#4444AA", width=2
            )

            # Y position start (bottom of canvas)
            y_current = MAX_STACK_HEIGHT + 5 - MARGIN

            # Draw packages from bottom to top
            for package in stack:          # stack[0] = base, stack[-1] = top
                y1 = y_current - PACKAGE_HEIGHT
                y2 = y_current
                x1 = 10
                x2 = STACK_WIDTH + 10

                # Subtle shadow
                canvas.create_rectangle(
                    x1 + 3, y1 + 3, x2 + 3, y2 + 3,
                    fill="#000000", outline=""
                )

                # Package rectangle
                canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=package["color"],
                    outline="white",
                    width=1,
                )

                # Text: package ID
                canvas.create_text(
                    (x1 + x2) // 2, y1 + 14,
                    text=package["id"],
                    font=PACKAGE_FONT,
                    fill="white",
                )

                # Text: package destination
                canvas.create_text(
                    (x1 + x2) // 2, y1 + 29,
                    text=f"→ {package['destination']}",
                    font=("Courier New", 8),
                    fill="#DDDDDD",
                )

                y_current -= PACKAGE_HEIGHT + PACKAGE_SPACING

            # "TOP" indicator on top package if stack not empty
            if stack:
                top_y = MAX_STACK_HEIGHT + 5 - MARGIN - len(stack) * (PACKAGE_HEIGHT + PACKAGE_SPACING)
                canvas.create_text(
                    STACK_WIDTH + 10, top_y + PACKAGE_HEIGHT // 2,
                    text="◄",
                    font=("Courier New", 10, "bold"),
                    fill=PRIMARY_ACCENT,
                    anchor="e",
                )

            # Update count label
            n = len(stack)
            canvas.lbl_count.config(
                text=f"{n} package{'s' if n != 1 else ''}",
                fg=STACK_TITLE_COLOR if n > 0 else "#555555",
            )

        # Update global statistics
        self.lbl_packages.config(text=str(self.truck.count_packages()))
        self.lbl_reorder.config(text=str(self.truck.reorderings))

    # ==========================================================
    # BUTTON CALLBACKS
    # ==========================================================

    def load_all(self):
        """Loads all example packages into the truck."""
        # Avoid duplicate loading if truck already has packages
        if self.truck.count_packages() > 0:
            self.lbl_status.config(
                text="⚠ Truck already has packages. Reset first.",
                fg="#FFD700"
            )
            return

        for package in data.PACKAGES_LIST_EXAMPLE:
            self.truck.load_package(package, strategy="zone")

        self.lbl_status.config(
            text=f"✅ {len(data.PACKAGES_LIST_EXAMPLE)} packages loaded in 4 stacks.",
            fg="#32CD32"
        )
        self.draw_stacks()

    def deliver(self):
        """Attempts to deliver the package at the selected stop."""
        destination = self.combo_stops.get()
        if not destination:
            self.lbl_status.config(text="⚠ Select a stop.", fg="#FFD700")
            return

        package, stack_id = self.truck.deliver_at_stop(destination)

        if package is not None:
            self.lbl_status.config(
                text=(
                    f"✅ Delivered {package['id']}\n"
                    f"   Zone: {package['zone']}\n"
                    f"   From Stack {stack_id + 1} → Stop {destination}"
                ),
                fg="#32CD32",
            )
        else:
            self.lbl_status.config(
                text=(
                    f"⚠ Reordering needed!\n"
                    f"   No top has destination {destination}.\n"
                    f"   Total reorderings: {self.truck.reorderings}"
                ),
                fg=PRIMARY_ACCENT,
            )

        self.draw_stacks()

    def reset(self):
        """Resets the truck and interface to initial state."""
        self.truck.reset()
        self.lbl_status.config(text="🔄 Simulation reset.", fg=TEXT_COLOR)
        self.draw_stacks()

    # ==========================================================
    # UTILITIES
    # ==========================================================

    @staticmethod
    def _btn(parent, text: str, command, color: str) -> tk.Button:
        """Creates a styled button with the specified color."""
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            font=NORMAL_FONT,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#FFFFFF",
            activeforeground="#000000",
            bd=0,
            padx=6,
        )

    def _center_window(self):
        """Centers the window on the monitor."""
        w = self.winfo_width()
        h = self.winfo_height()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")
