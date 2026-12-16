from pathlib import Path

import mesa

from evacuation.config import SimulationConfig
from evacuation.layout import load_layout
from evacuation.terrain import TerrainCell


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class EvacuationModel(mesa.Model):
    def __init__(
        self,
        *,
        layout_path: str = "scenarios/building_01.txt",
        seed: int = 42,
    ):
        super().__init__(rng=seed)

        path = Path(layout_path)
        if not path.is_absolute():
            path = PROJECT_ROOT / path

        self.layout = load_layout(path)

        self.config = SimulationConfig(
            width=self.layout.width,
            height=self.layout.height,
            seed=seed,
        )

        self.grid = mesa.space.MultiGrid(
            width=self.layout.width,
            height=self.layout.height,
            torus=False,
        )

        for position in sorted(self.layout.walls):
            wall = TerrainCell(self, cell_type="wall")
            self.grid.place_agent(wall, position)

        for position in sorted(self.layout.exits):
            exit_cell = TerrainCell(self, cell_type="exit")
            self.grid.place_agent(exit_cell, position)

    def step(self):
        # Mesa advances its step counter automatically.
        # Simulation phases will be added in a later increment.
        pass
