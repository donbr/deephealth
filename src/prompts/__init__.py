"""System prompts for the wellness agent system."""

from .coordinator import COORDINATOR_SYSTEM_PROMPT
from .exercise import EXERCISE_COACH_PROMPT
from .nutrition import NUTRITION_COACH_PROMPT
from .mindfulness import MINDFULNESS_COACH_PROMPT

__all__ = [
    "COORDINATOR_SYSTEM_PROMPT",
    "EXERCISE_COACH_PROMPT",
    "NUTRITION_COACH_PROMPT",
    "MINDFULNESS_COACH_PROMPT",
]
