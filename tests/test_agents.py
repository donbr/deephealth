"""Unit tests for agent configurations."""

import pytest

from src.agents.exercise_coach import EXERCISE_COACH_CONFIG
from src.agents.nutrition_coach import NUTRITION_COACH_CONFIG
from src.agents.mindfulness_coach import MINDFULNESS_COACH_CONFIG
from src.config.settings import SPECIALIST_MODEL


class TestExerciseCoachConfig:
    """Tests for Exercise Coach configuration."""

    def test_has_required_fields(self):
        """Test that config has all required fields."""
        required = ["name", "description", "system_prompt", "tools", "model"]
        for field in required:
            assert field in EXERCISE_COACH_CONFIG

    def test_uses_specialist_model(self):
        """Test that specialist model is used."""
        assert EXERCISE_COACH_CONFIG["model"] == SPECIALIST_MODEL

    def test_name_is_exercise_coach(self):
        """Test correct name."""
        assert EXERCISE_COACH_CONFIG["name"] == "exercise-coach"

    def test_prompt_mentions_safety(self):
        """Test that prompt includes safety guidance."""
        prompt = EXERCISE_COACH_CONFIG["system_prompt"]
        assert "SAFETY" in prompt.upper() or "safety" in prompt.lower()

    def test_prompt_mentions_form(self):
        """Test that prompt mentions form/technique."""
        prompt = EXERCISE_COACH_CONFIG["system_prompt"]
        assert "form" in prompt.lower() or "technique" in prompt.lower()


class TestNutritionCoachConfig:
    """Tests for Nutrition Coach configuration."""

    def test_has_required_fields(self):
        """Test that config has all required fields."""
        required = ["name", "description", "system_prompt", "tools", "model"]
        for field in required:
            assert field in NUTRITION_COACH_CONFIG

    def test_uses_specialist_model(self):
        """Test that specialist model is used."""
        assert NUTRITION_COACH_CONFIG["model"] == SPECIALIST_MODEL

    def test_name_is_nutrition_coach(self):
        """Test correct name."""
        assert NUTRITION_COACH_CONFIG["name"] == "nutrition-coach"

    def test_prompt_mentions_allergies(self):
        """Test that prompt includes allergy guidance."""
        prompt = NUTRITION_COACH_CONFIG["system_prompt"]
        assert "allerg" in prompt.lower()

    def test_prompt_mentions_hydration(self):
        """Test that prompt mentions hydration."""
        prompt = NUTRITION_COACH_CONFIG["system_prompt"]
        assert "hydrat" in prompt.lower() or "water" in prompt.lower()


class TestMindfulnessCoachConfig:
    """Tests for Mindfulness Coach configuration."""

    def test_has_required_fields(self):
        """Test that config has all required fields."""
        required = ["name", "description", "system_prompt", "tools", "model"]
        for field in required:
            assert field in MINDFULNESS_COACH_CONFIG

    def test_uses_specialist_model(self):
        """Test that specialist model is used."""
        assert MINDFULNESS_COACH_CONFIG["model"] == SPECIALIST_MODEL

    def test_name_is_mindfulness_coach(self):
        """Test correct name."""
        assert MINDFULNESS_COACH_CONFIG["name"] == "mindfulness-coach"

    def test_prompt_mentions_stress(self):
        """Test that prompt includes stress management."""
        prompt = MINDFULNESS_COACH_CONFIG["system_prompt"]
        assert "stress" in prompt.lower()

    def test_prompt_mentions_sleep(self):
        """Test that prompt mentions sleep."""
        prompt = MINDFULNESS_COACH_CONFIG["system_prompt"]
        assert "sleep" in prompt.lower()

    def test_prompt_mentions_meditation(self):
        """Test that prompt mentions meditation."""
        prompt = MINDFULNESS_COACH_CONFIG["system_prompt"]
        assert "meditation" in prompt.lower() or "mindfulness" in prompt.lower()


class TestCoordinatorPrompt:
    """Tests for Coordinator system prompt."""

    def test_prompt_exists(self):
        """Test that coordinator prompt exists."""
        from src.prompts.coordinator import COORDINATOR_SYSTEM_PROMPT
        assert COORDINATOR_SYSTEM_PROMPT is not None
        assert len(COORDINATOR_SYSTEM_PROMPT) > 100

    def test_prompt_mentions_safety(self):
        """Test that prompt includes safety-first guidance."""
        from src.prompts.coordinator import COORDINATOR_SYSTEM_PROMPT
        assert "SAFETY" in COORDINATOR_SYSTEM_PROMPT.upper()
        assert "CRITICAL" in COORDINATOR_SYSTEM_PROMPT.upper()

    def test_prompt_mentions_phases(self):
        """Test that prompt mentions coaching phases."""
        from src.prompts.coordinator import COORDINATOR_SYSTEM_PROMPT
        assert "Discovery" in COORDINATOR_SYSTEM_PROMPT
        assert "Planning" in COORDINATOR_SYSTEM_PROMPT
        assert "Execution" in COORDINATOR_SYSTEM_PROMPT

    def test_prompt_mentions_specialists(self):
        """Test that prompt mentions specialist coaches."""
        from src.prompts.coordinator import COORDINATOR_SYSTEM_PROMPT
        assert "Exercise Coach" in COORDINATOR_SYSTEM_PROMPT
        assert "Nutrition Coach" in COORDINATOR_SYSTEM_PROMPT
        assert "Mindfulness Coach" in COORDINATOR_SYSTEM_PROMPT

    def test_prompt_mentions_cross_domain(self):
        """Test that prompt mentions cross-domain awareness."""
        from src.prompts.coordinator import COORDINATOR_SYSTEM_PROMPT
        assert "cross-domain" in COORDINATOR_SYSTEM_PROMPT.lower() or "interconnected" in COORDINATOR_SYSTEM_PROMPT.lower()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
