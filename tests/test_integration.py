"""Integration tests for the wellness agent system.

These tests verify that components work together correctly.
Note: These tests require valid API keys and will make actual API calls.
Run with: pytest tests/test_integration.py -v --run-integration
"""

import pytest
import os

from src.tools.memory import (
    get_user_profile,
    save_to_profile,
    get_safety_context,
    save_safety_info,
    save_domain_info,
    get_domain_info,
)
from src.memory.store import reset_memory_store


# Mark all tests in this module as integration tests
pytestmark = pytest.mark.integration


def has_api_keys():
    """Check if required API keys are available."""
    return bool(os.getenv("ANTHROPIC_API_KEY") and os.getenv("OPENAI_API_KEY"))


# Note: TestPlanningWorkflow removed. Planning functionality is now provided
# by the built-in TodoListMiddleware from deepagents, which provides write_todos
# and read_todos tools automatically. The middleware handles todo state internally
# via LangGraph's `todos` key. See AGENTS.md for wellness-specific planning guidance.


class TestMemoryWorkflow:
    """Test the memory workflow end-to-end."""

    def setup_method(self):
        """Reset state before each test."""
        reset_memory_store()

    def test_full_user_profile_workflow(self):
        """Test creating and managing a full user profile."""
        user_id = "integration_test_user"

        # Save profile info
        save_to_profile.invoke({
            "user_id": user_id,
            "category": "profile",
            "key": "name",
            "value": "Test User"
        })
        save_to_profile.invoke({
            "user_id": user_id,
            "category": "profile",
            "key": "age",
            "value": "35"
        })

        # Save goals
        save_to_profile.invoke({
            "user_id": user_id,
            "category": "goals",
            "key": "primary",
            "value": "Improve sleep quality"
        })

        # Save safety context
        save_safety_info.invoke({
            "user_id": user_id,
            "safety_type": "allergies",
            "info": "Peanuts"
        })
        save_safety_info.invoke({
            "user_id": user_id,
            "safety_type": "medications",
            "info": "None"
        })

        # Save domain info
        save_domain_info.invoke({
            "user_id": user_id,
            "domain": "exercise",
            "key": "fitness_level",
            "value": "beginner"
        })
        save_domain_info.invoke({
            "user_id": user_id,
            "domain": "mindfulness",
            "key": "meditation_experience",
            "value": "none"
        })

        # Verify profile
        profile = get_user_profile.invoke({"user_id": user_id})
        assert "Test User" in profile
        assert "35" in profile
        assert "Improve sleep" in profile

        # Verify safety context
        safety = get_safety_context.invoke({"user_id": user_id})
        assert "Peanuts" in safety
        assert "CRITICAL" in safety

        # Verify domain info
        exercise = get_domain_info.invoke({"user_id": user_id, "domain": "exercise"})
        assert "beginner" in exercise

        mindfulness = get_domain_info.invoke({"user_id": user_id, "domain": "mindfulness"})
        assert "none" in mindfulness


class TestCrossDomainIntegration:
    """Test cross-domain information flow."""

    def setup_method(self):
        """Reset state before each test."""
        reset_memory_store()

    def test_safety_context_across_domains(self):
        """Test that safety context is available for all domain queries."""
        user_id = "cross_domain_test_user"

        # Save safety context
        save_safety_info.invoke({
            "user_id": user_id,
            "safety_type": "allergies",
            "info": "Shellfish, dairy"
        })
        save_safety_info.invoke({
            "user_id": user_id,
            "safety_type": "physical_limitations",
            "info": "Lower back injury"
        })

        # Verify safety context is retrievable
        safety = get_safety_context.invoke({"user_id": user_id})
        assert "Shellfish" in safety
        assert "dairy" in safety
        assert "Lower back" in safety

    def test_domain_info_isolation(self):
        """Test that domain info is properly isolated."""
        user_id = "isolation_test_user"

        # Save to different domains
        save_domain_info.invoke({
            "user_id": user_id,
            "domain": "exercise",
            "key": "level",
            "value": "intermediate"
        })
        save_domain_info.invoke({
            "user_id": user_id,
            "domain": "nutrition",
            "key": "level",
            "value": "beginner"
        })

        # Verify isolation
        exercise = get_domain_info.invoke({"user_id": user_id, "domain": "exercise"})
        nutrition = get_domain_info.invoke({"user_id": user_id, "domain": "nutrition"})

        assert "intermediate" in exercise
        assert "beginner" not in exercise
        assert "beginner" in nutrition
        assert "intermediate" not in nutrition


@pytest.mark.skipif(not has_api_keys(), reason="API keys not available")
class TestCoordinatorIntegration:
    """Test the full coordinator with API calls.

    Note: These tests make actual API calls and require valid API keys.
    """

    def setup_method(self):
        """Reset state before each test."""
        reset_memory_store()

    def test_coordinator_creation(self):
        """Test that coordinator can be created."""
        from src.agents.coordinator import create_wellness_coordinator

        coordinator = create_wellness_coordinator()
        assert coordinator is not None

    def test_coordinator_initial_response(self):
        """Test coordinator responds to initial message."""
        from src.agents.coordinator import create_wellness_coordinator

        coordinator = create_wellness_coordinator()
        user_id = "api_test_user"

        result = coordinator.invoke({
            "messages": [{
                "role": "user",
                "content": f"My user_id is {user_id}. I want to get healthier."
            }]
        })

        assert "messages" in result
        assert len(result["messages"]) > 0
        # Response should be from assistant
        assert result["messages"][-1].type in ["ai", "assistant"]


if __name__ == "__main__":
    # Run non-integration tests by default
    pytest.main([__file__, "-v", "-m", "not integration"])
