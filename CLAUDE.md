# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Multi-agent wellness coaching system using DeepAgents + LangGraph. A Claude Sonnet coordinator orchestrates three GPT-4o-mini specialist coaches (Exercise, Nutrition, Mindfulness) through a three-phase workflow: Discovery → Planning → Execution.

## Commands

```bash
# Install dependencies
uv sync

# Run interactive session
uv run python main.py

# Run test mode
uv run python main.py --test

# Run unit tests
uv run pytest tests/test_tools.py tests/test_agents.py -v

# Run integration tests (requires API keys)
uv run pytest tests/test_integration.py -v --run-integration

# Run single test
uv run pytest tests/test_tools.py::test_save_to_profile -v
```

## Required Environment Variables

Copy `.env.example` to `.env` and set:
- `ANTHROPIC_API_KEY` - Required for coordinator (Claude)
- `OPENAI_API_KEY` - Required for specialist coaches (GPT-4o-mini)

## Architecture

```
Wellness Coordinator (Claude Sonnet)
├── Exercise Coach (GPT-4o-mini)
├── Nutrition Coach (GPT-4o-mini)
└── Mindfulness Coach (GPT-4o-mini)
```

**Key modules:**
- `src/agents/coordinator.py` - Main agent factory using `deepagents.create_deep_agent()`
- `src/agents/{exercise,nutrition,mindfulness}_coach.py` - Specialist configurations
- `src/tools/memory.py` - Profile, safety context, domain info, milestones
- `src/tools/wellness.py` - Access to wellness guide content
- `src/prompts/` - System prompts for each agent
- `src/state/schemas.py` - WellnessState TypedDict for LangGraph
- `src/memory/store.py` - InMemoryStore singleton + checkpointing

**Planning:** Uses built-in `TodoListMiddleware` from deepagents - do NOT implement custom planning. Use `write_todos`/`read_todos` with phase tags: `[discovery]`, `[planning]`, `[execution]` and domain tags: `[exercise]`, `[nutrition]`, `[mindfulness]`.

## Safety-First Design

CRITICAL before any recommendation:
1. Call `get_safety_context(user_id)`
2. Check allergies, medications, medical conditions
3. Never suggest anything conflicting with safety constraints
4. Consider cross-domain impacts (sleep affects exercise/nutrition)

See `AGENTS.md` for detailed agent instructions and planning patterns.

## Testing

- `@pytest.mark.integration` marks tests requiring API keys
- `reset_state()` fixture auto-clears memory store before/after each test
- Run integration tests with `--run-integration` flag

## Workspace

Runtime data stored in `./workspace/` (gitignored):
- `user_profiles/`, `assessments/`, `plans/`, `progress/`
