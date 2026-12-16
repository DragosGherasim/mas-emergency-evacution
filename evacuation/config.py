from dataclasses import dataclass


@dataclass(frozen=True)
class SimulationConfig:
    width: int = 25
    height: int = 25
    num_evacuees: int = 20

    vision_radius: int = 4
    emergency_delay: int = 20

    query_cooldown: int = 5
    reply_timeout: int = 2
    follow_timeout: int = 10

    max_evacuation_steps: int = 1000
    seed: int = 42

    def __post_init__(self):
        positive_fields = (
            "width",
            "height",
            "num_evacuees",
            "query_cooldown",
            "reply_timeout",
            "follow_timeout",
            "max_evacuation_steps",
        )

        for name in positive_fields:
            value = getattr(self, name)
            if type(value) is not int or value <= 0:
                raise ValueError(f"{name} must be a positive integer.")

        nonnegative_fields = (
            "vision_radius",
            "emergency_delay",
            "seed",
        )

        for name in nonnegative_fields:
            value = getattr(self, name)
            if type(value) is not int or value < 0:
                raise ValueError(
                    f"{name} must be a nonnegative integer."
                )
