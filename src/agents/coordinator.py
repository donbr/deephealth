"""Wellness Coordinator - Main orchestrating agent."""

from pathlib import Path
from typing import Optional

from langchain_core.language_models import BaseChatModel
from langchain_anthropic import ChatAnthropic
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend

from ..config.settings import COORDINATOR_MODEL, WORKSPACE_PATH
from ..prompts.coordinator import COORDINATOR_SYSTEM_PROMPT
from ..tools.memory import (
    get_user_profile,
    save_to_profile,
    get_safety_context,
    save_safety_info,
    save_domain_info,
    get_domain_info,
    log_milestone,
)
from ..tools.wellness import (
    read_wellness_guide,
    search_wellness_guide,
)
from .exercise_coach import EXERCISE_COACH_CONFIG
from .nutrition_coach import NUTRITION_COACH_CONFIG
from .mindfulness_coach import MINDFULNESS_COACH_CONFIG


def setup_workspace() -> Path:
    """Create the workspace directory structure.

    Returns:
        Path to the workspace root
    """
    workspace = WORKSPACE_PATH
    workspace.mkdir(exist_ok=True)

    # Create subdirectories for context management
    subdirs = [
        "user_profiles",
        "assessments",
        "plans",
        "progress",
        "resources/exercise",
        "resources/nutrition",
        "resources/mindfulness",
    ]

    for subdir in subdirs:
        (workspace / subdir).mkdir(parents=True, exist_ok=True)

    return workspace


def create_wellness_coordinator(
    model: Optional[BaseChatModel] = None,
    workspace_path: Optional[Path] = None,
) -> "DeepAgent":
    """Create the Wellness Coordinator Deep Agent.

    The coordinator orchestrates three specialist coaches (Exercise, Nutrition,
    Mindfulness) to provide comprehensive wellness guidance.

    Planning/todo functionality is provided by the built-in TodoListMiddleware,
    which automatically attaches write_todos and read_todos tools. See AGENTS.md
    for wellness-specific planning guidance.

    Args:
        model: Optional custom model. Defaults to Claude Sonnet.
        workspace_path: Optional custom workspace path.

    Returns:
        Configured DeepAgent for wellness coordination

    Example:
        coordinator = create_wellness_coordinator()
        result = coordinator.invoke({
            "messages": [{"role": "user", "content": "I want to get healthier"}]
        })
    """
    # Setup workspace
    workspace = workspace_path or setup_workspace()

    # Initialize model
    if model is None:
        # Parse the model string (format: "provider:model_name")
        provider, model_name = COORDINATOR_MODEL.split(":")
        if provider == "anthropic":
            model = ChatAnthropic(model=model_name)
        else:
            raise ValueError(f"Unsupported provider: {provider}")

    # Create filesystem backend
    filesystem_backend = FilesystemBackend(
        root_dir=str(workspace),
        virtual_mode=True
    )

    # Collect all tools
    # Note: write_todos and read_todos are auto-attached by TodoListMiddleware
    coordinator_tools = [
        # Memory tools
        get_user_profile,
        save_to_profile,
        get_safety_context,
        save_safety_info,
        save_domain_info,
        get_domain_info,
        log_milestone,
        # Wellness guide tools
        read_wellness_guide,
        search_wellness_guide,
    ]

    # Create the coordinator
    wellness_coordinator = create_deep_agent(
        model=model,
        tools=coordinator_tools,
        backend=filesystem_backend,
        subagents=[
            EXERCISE_COACH_CONFIG,
            NUTRITION_COACH_CONFIG,
            MINDFULNESS_COACH_CONFIG,
        ],
        system_prompt=COORDINATOR_SYSTEM_PROMPT,
    )

    return wellness_coordinator


def get_specialist_configs() -> list:
    """Get all specialist subagent configurations.

    Returns:
        List of specialist configuration dictionaries
    """
    return [
        EXERCISE_COACH_CONFIG,
        NUTRITION_COACH_CONFIG,
        MINDFULNESS_COACH_CONFIG,
    ]
