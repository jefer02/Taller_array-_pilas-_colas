# ============================================================
# truck.py — Pure logic of the truck with Multi-Pile LIFO
# ============================================================


class TruckMultiPile:
    """
    Delivery truck with Multi-Pile LIFO system.

    The truck has `num_stacks` independent stacks.
    Each package is assigned to a stack based on its zone (hash % num_stacks),
    grouping packages from the same neighborhood in the same stack to maximize
    deliveries without reordering.
    """

    def __init__(self, num_stacks: int = 4):
        self.num_stacks = num_stacks
        # Each stack is a Python list; append() = push, pop() = pop
        self.stacks: list[list[dict]] = [[] for _ in range(num_stacks)]
        # Counter of deliveries that required reordering
        self.reorderings: int = 0
        # History of deliveries made in this session
        self.history: list[dict] = []

    # ----------------------------------------------------------
    # Load
    # ----------------------------------------------------------

    def load_package(self, package: dict, strategy: str = "zone") -> int:
        """
        Inserts a package into the assigned stack according to its zone.

        Strategy "zone": hash(zone) % num_stacks
        Returns the index of the stack where it was placed.
        """
        stack_id = hash(package["zone"]) % self.num_stacks
        self.stacks[stack_id].append(package)
        return stack_id

    # ----------------------------------------------------------
    # Delivery
    # ----------------------------------------------------------

    def deliver_at_stop(self, destination: str) -> tuple[dict | None, int]:
        """
        Attempts to deliver the package with `destination` from the top of any stack.

        Traverses ALL stacks and checks if the top matches the destination.
        - If match found: performs pop() and returns (package, stack_id).
        - If no top matches: increments reorderings and returns (None, -1).

        Note: does not move packages between stacks; simply reports that
        manual intervention is needed (reordering).
        """
        for stack_id, stack in enumerate(self.stacks):
            if stack and stack[-1]["destination"] == destination:
                package = stack.pop()
                self.history.append({
                    "package": package,
                    "stack_id": stack_id,
                    "reordering": False,
                })
                return package, stack_id

        # No top matches → reordering necessary
        self.reorderings += 1
        self.history.append({
            "package": None,
            "stack_id": -1,
            "destination_sought": destination,
            "reordering": True,
        })
        return None, -1

    # ----------------------------------------------------------
    # Status queries
    # ----------------------------------------------------------

    def get_visual_status(self) -> list[list[dict]]:
        """
        Returns the status of each stack with packages ordered
        from bottom to top (base → top), ready to draw.
        """
        return [list(stack) for stack in self.stacks]

    def count_packages(self) -> int:
        """Returns the total number of packages currently in the truck."""
        return sum(len(p) for p in self.stacks)

    def packages_per_stack(self) -> list[int]:
        """Returns the number of packages in each stack."""
        return [len(p) for p in self.stacks]

    # ----------------------------------------------------------
    # Reset
    # ----------------------------------------------------------

    def reset(self):
        """Empties all stacks and resets counters."""
        self.stacks = [[] for _ in range(self.num_stacks)]
        self.reorderings = 0
        self.history.clear()
