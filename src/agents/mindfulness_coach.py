"""Mindfulness Coach specialist subagent configuration."""

from ..config.settings import SPECIALIST_MODEL
from ..prompts.mindfulness import MINDFULNESS_COACH_PROMPT

MINDFULNESS_COACH_CONFIG = {
    "name": "mindfulness-coach",
    "description": """Expert in stress management, sleep optimization, and mental wellness.
Use for:
- Meditation and mindfulness practices
- Stress reduction techniques
- Sleep hygiene and insomnia management
- Breathing exercises and relaxation
- Building calming routines (morning/evening)
- Work-life balance and digital wellness

Note: For serious mental health concerns, recommend professional help.""",
    "system_prompt": MINDFULNESS_COACH_PROMPT,
    "tools": [],  # Specialists use coordinator's tools
    "model": SPECIALIST_MODEL,
}
