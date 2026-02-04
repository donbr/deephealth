"""Agent configurations for the wellness agent system."""

from .coordinator import create_wellness_coordinator
from .exercise_coach import EXERCISE_COACH_CONFIG
from .nutrition_coach import NUTRITION_COACH_CONFIG
from .mindfulness_coach import MINDFULNESS_COACH_CONFIG

__all__ = [
    "create_wellness_coordinator",
    "EXERCISE_COACH_CONFIG",
    "NUTRITION_COACH_CONFIG",
    "MINDFULNESS_COACH_CONFIG",
]
