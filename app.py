from mesa.visualization import SolaraViz, make_space_component

from evacuation.model import EvacuationModel


def agent_portrayal(agent):
    if agent.cell_type == "wall":
        return {
            "color": "#444444",
            "marker": "s",
            "size": 300,
            "zorder": 1,
        }

    if agent.cell_type == "exit":
        return {
            "color": "#2E9D50",
            "marker": "s",
            "size": 300,
            "zorder": 2,
        }

    return {}


model_params = {
    "layout_path": "scenarios/building_01.txt",
    "seed": 42,
}

model = EvacuationModel(**model_params)

space_component = make_space_component(
    agent_portrayal=agent_portrayal,
)

page = SolaraViz(
    model=model,
    components=[(space_component, 0)],
    model_params=model_params,
    name="Emergency Evacuation",
)
