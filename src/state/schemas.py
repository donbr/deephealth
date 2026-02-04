"""TypedDict state definitions for the wellness agent system."""

from typing import Annotated, Optional
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class WellnessState(TypedDict):
    """State for the Wellness Coordinator system.

    Attributes:
        messages: Conversation history with automatic message aggregation
        user_id: Unique user identifier
        current_phase: Discovery, Planning, or Execution phase
        active_domains: Which wellness domains are currently in focus
        safety_context: Critical safety info (allergies, medications, conditions)
        feedback: User feedback from the current interaction
    """
    messages: Annotated[list[BaseMessage], add_messages]
    user_id: str
    current_phase: str  # "discovery", "planning", "execution"
    active_domains: list[str]  # ["exercise", "nutrition", "mindfulness"]
    safety_context: Optional[str]
    feedback: str


# Note: TodoItem TypedDict removed. Planning/todo functionality is now provided
# by the built-in TodoListMiddleware from deepagents, which manages todo state
# internally via LangGraph's `todos` key. See AGENTS.md for wellness-specific
# planning guidance using write_todos and read_todos tools.
