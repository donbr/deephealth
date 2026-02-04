"""Pytest configuration and fixtures for Deep Health Wellness Agent tests."""

import pytest
import sys
from pathlib import Path

# Add src to path for imports
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path.parent))


def pytest_configure(config):
    """Configure custom markers."""
    config.addinivalue_line(
        "markers", "integration: mark test as integration test (requires API keys)"
    )


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        "--run-integration",
        action="store_true",
        default=False,
        help="run integration tests that require API keys"
    )


def pytest_collection_modifyitems(config, items):
    """Skip integration tests unless --run-integration is specified."""
    if config.getoption("--run-integration"):
        return

    skip_integration = pytest.mark.skip(reason="need --run-integration option to run")
    for item in items:
        if "integration" in item.keywords:
            item.add_marker(skip_integration)


@pytest.fixture(autouse=True)
def reset_state():
    """Reset global state before each test.

    Note: Planning/todo state is now managed by the built-in TodoListMiddleware
    from deepagents, which handles state internally via LangGraph. We only need
    to reset the memory store here.
    """
    from src.memory.store import reset_memory_store

    # Clear before test
    reset_memory_store()

    yield

    # Clear after test
    reset_memory_store()
