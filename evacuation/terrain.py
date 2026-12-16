import mesa


class TerrainCell(mesa.Agent):
    def __init__(self, model, cell_type: str):
        super().__init__(model)
        self.cell_type = cell_type
