"""Exercise Coach specialist subagent configuration."""

from ..config.settings import SPECIALIST_MODEL
from ..prompts.exercise import EXERCISE_COACH_PROMPT

EXERCISE_COACH_CONFIG = {
    "name": "exercise-coach",
    "description": """Expert in physical fitness, exercise programming, and movement guidance.
Use for:
- Workout recommendations and programming
- Exercise form and technique guidance
- Exercises for specific issues (back pain, neck tension, posture)
- Building sustainable fitness habits
- Questions about exercise progression and recovery""",
    "system_prompt": EXERCISE_COACH_PROMPT,
    "tools": [],  # Specialists use coordinator's tools
    "model": SPECIALIST_MODEL,
}
