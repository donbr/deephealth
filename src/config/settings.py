"""Configuration and constants for the Deep Health Wellness Agent."""

from pathlib import Path

# Model configuration
COORDINATOR_MODEL = "anthropic:claude-sonnet-4-20250514"
SPECIALIST_MODEL = "openai:gpt-4o-mini"
EMBEDDING_MODEL = "text-embedding-3-small"

# Workspace paths
WORKSPACE_PATH = Path(__file__).parent.parent.parent / "workspace"

# Wellness domains
DOMAINS = ["exercise", "nutrition", "mindfulness"]

# Phase definitions
PHASES = ["discovery", "planning", "execution"]

# Note: TODO_STATUSES removed. Planning/todo functionality is now provided
# by the built-in TodoListMiddleware from deepagents, which manages todo
# status internally. See AGENTS.md for wellness-specific planning guidance.
