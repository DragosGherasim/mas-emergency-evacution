from dataclasses import dataclass
from pathlib import Path


Position = tuple[int, int]


@dataclass(frozen=True)
class BuildingLayout:
    width: int
    height: int
    walls: frozenset[Position]
    exits: frozenset[Position]

    def in_bounds(self, position: Position) -> bool:
        x, y = position
        return 0 <= x < self.width and 0 <= y < self.height

    def is_walkable(self, position: Position) -> bool:
        return self.in_bounds(position) and position not in self.walls

    def is_exit(self, position: Position) -> bool:
        return position in self.exits


def load_layout(path: str | Path) -> BuildingLayout:
    rows = Path(path).read_text(encoding="utf-8").splitlines()

    if not rows or not rows[0]:
        raise ValueError("The building layout must not be empty.")

    width = len(rows[0])
    height = len(rows)

    walls: set[Position] = set()
    exits: set[Position] = set()
    allowed_symbols = {"#", ".", "E"}

    for row_index, row in enumerate(rows):
        if len(row) != width:
            raise ValueError(
                f"Row {row_index + 1} has {len(row)} cells. "
                f"Expected {width}."
            )

        # The first text row is the top of the grid.
        y = height - 1 - row_index

        for x, symbol in enumerate(row):
            if symbol not in allowed_symbols:
                raise ValueError(
                    f"Invalid symbol {symbol!r} at "
                    f"row {row_index + 1}, column {x + 1}."
                )

            position = (x, y)

            if symbol == "#":
                walls.add(position)
            elif symbol == "E":
                exits.add(position)

    if not exits:
        raise ValueError("The building must contain at least one exit.")

    return BuildingLayout(
        width=width,
        height=height,
        walls=frozenset(walls),
        exits=frozenset(exits),
    )
