"""Nutrition Coach specialist subagent configuration."""

from ..config.settings import SPECIALIST_MODEL
from ..prompts.nutrition import NUTRITION_COACH_PROMPT

NUTRITION_COACH_CONFIG = {
    "name": "nutrition-coach",
    "description": """Expert in nutrition, meal planning, and healthy eating habits.
Use for:
- Meal planning and preparation guidance
- Dietary accommodations (allergies, vegetarian, etc.)
- Hydration strategies
- Understanding macronutrients and micronutrients
- Building sustainable eating habits
- Shopping and meal prep tips

IMPORTANT: Always check user's allergies before making food recommendations.""",
    "system_prompt": NUTRITION_COACH_PROMPT,
    "tools": [],  # Specialists use coordinator's tools
    "model": SPECIALIST_MODEL,
}
