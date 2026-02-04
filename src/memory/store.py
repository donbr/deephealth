"""Memory store configuration for the wellness agent system."""

from langgraph.store.memory import InMemoryStore
from langgraph.checkpoint.memory import MemorySaver


# Global memory store instance
_memory_store: InMemoryStore | None = None


def create_memory_store() -> InMemoryStore:
    """Create or return the shared memory store instance.

    Returns:
        InMemoryStore instance for the wellness agent system
    """
    global _memory_store
    if _memory_store is None:
        _memory_store = InMemoryStore()
    return _memory_store


def get_memory_store() -> InMemoryStore:
    """Get the current memory store instance.

    Returns:
        The active InMemoryStore instance

    Raises:
        RuntimeError: If store hasn't been created yet
    """
    if _memory_store is None:
        return create_memory_store()
    return _memory_store


def create_checkpointer() -> MemorySaver:
    """Create a checkpointer for conversation persistence.

    Returns:
        MemorySaver instance for checkpointing
    """
    return MemorySaver()


def reset_memory_store() -> InMemoryStore:
    """Reset the memory store (useful for testing).

    Returns:
        Fresh InMemoryStore instance
    """
    global _memory_store
    _memory_store = InMemoryStore()
    return _memory_store
