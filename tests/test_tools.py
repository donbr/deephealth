"""Unit tests for wellness agent tools."""

import pytest
from datetime import datetime

# Import tools
from src.tools.memory import (
    get_user_profile,
    save_to_profile,
    get_safety_context,
    save_safety_info,
    save_domain_info,
    get_domain_info,
    log_milestone,
)
from src.tools.wellness import (
    read_wellness_guide,
    search_wellness_guide,
)
from src.memory.store import reset_memory_store


# Note: Planning/todo tests removed. Planning functionality is now provided
# by the built-in TodoListMiddleware from deepagents, which provides
# write_todos and read_todos tools automatically. See AGENTS.md for
# wellness-specific planning guidance.


class TestMemoryTools:
    """Tests for the memory tools."""

    def setup_method(self):
        """Reset memory store before each test."""
        reset_memory_store()

    def test_save_and_get_user_profile(self):
        """Test saving and retrieving user profile data."""
        user_id = "test_user_1"

        save_to_profile.invoke({
            "user_id": user_id,
            "category": "profile",
            "key": "name",
            "value": "Test User"
        })

        result = get_user_profile.invoke({"user_id": user_id})

        assert "Test User" in result
        assert "PROFILE" in result

    def test_save_and_get_safety_context(self):
        """Test saving and retrieving safety context."""
        user_id = "test_user_2"

        save_safety_info.invoke({
            "user_id": user_id,
            "safety_type": "allergies",
            "info": "Peanuts, dairy"
        })

        result = get_safety_context.invoke({"user_id": user_id})

        assert "Peanuts, dairy" in result
        assert "ALLERGIES" in result
        assert "CRITICAL" in result

    def test_save_and_get_domain_info(self):
        """Test saving and retrieving domain-specific info."""
        user_id = "test_user_3"

        save_domain_info.invoke({
            "user_id": user_id,
            "domain": "exercise",
            "key": "fitness_level",
            "value": "beginner"
        })

        result = get_domain_info.invoke({"user_id": user_id, "domain": "exercise"})

        assert "beginner" in result
        assert "EXERCISE" in result

    def test_invalid_domain(self):
        """Test that invalid domain returns error message."""
        result = save_domain_info.invoke({
            "user_id": "test",
            "domain": "invalid",
            "key": "test",
            "value": "test"
        })

        assert "Invalid domain" in result

    def test_log_milestone(self):
        """Test logging milestones."""
        user_id = "test_user_4"

        result = log_milestone.invoke({
            "user_id": user_id,
            "domain": "exercise",
            "milestone": "First workout completed",
            "details": "30-minute walk"
        })

        assert "Logged milestone" in result
        assert "exercise" in result


class TestWellnessTools:
    """Tests for the wellness guide tools."""

    def test_read_wellness_guide_full(self):
        """Test reading the full wellness guide."""
        result = read_wellness_guide.invoke({"section": ""})

        assert "Personal Wellness Guide" in result or "truncated" in result

    def test_read_wellness_guide_section(self):
        """Test reading a specific section."""
        result = read_wellness_guide.invoke({"section": "exercise"})

        assert "EXERCISE" in result or "Exercise" in result

    def test_read_wellness_guide_invalid_section(self):
        """Test invalid section returns error."""
        result = read_wellness_guide.invoke({"section": "invalid"})

        assert "Unknown section" in result or "Available sections" in result

    def test_search_wellness_guide(self):
        """Test searching the wellness guide."""
        result = search_wellness_guide.invoke({"query": "sleep"})

        assert "sleep" in result.lower() or "Sleep" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
