# Deep Health Wellness Agent

A multi-subagent wellness coaching system built with [deepagents](https://github.com/langchain-ai/deepagents) and LangGraph.

## Quick Start Resources

New to Deep Agents? Start here:

- [Deep Agents Cheatsheet](reference/07_Deep_Agents_CHEATSHEET.md) - Quick reference for all key concepts
- [Deep Agents Slides](reference/07_Deep_Agents_Slides.md) - Session presentation with architecture diagrams

## Overview

The Wellness Coordinator orchestrates three specialist coaches to provide comprehensive health guidance:

- **Exercise Coach** - Physical fitness, workouts, movement, and form guidance
- **Nutrition Coach** - Meal planning, diet optimization, and hydration
- **Mindfulness Coach** - Stress management, sleep optimization, and meditation

## Setup

### Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

### Installation

```bash
# Clone the repository
cd deephealth

# Install dependencies with uv
uv sync

# Or with pip
pip install -e .
```

### Environment Variables

Create a `.env` file with your API keys (see `.env.example`):

```bash
# Required
ANTHROPIC_API_KEY=your_anthropic_key
OPENAI_API_KEY=your_openai_key

# Recommended: LangSmith for tracing and debugging
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=deep-health-wellness
```

**LangSmith Tracing** - Highly recommended for debugging multi-agent workflows. Sign up at [smith.langchain.com](https://smith.langchain.com/) to get your API key. Traces show the full execution flow across coordinator and specialist agents.

## Usage

### Interactive CLI

Start an interactive wellness coaching session:

```bash
uv run python main.py
```

Available commands during the session:
- Type your message to chat with the coordinator
- `profile` - View your user profile
- `safety` - View your safety context (allergies, medications, conditions)
- `clear` - Reset the session
- `quit` or `exit` - End the session

### System Test

Run a quick test to verify the system is working:

```bash
uv run python main.py --test
```

### Running Tests

```bash
# Run unit tests
uv run pytest tests/test_tools.py -v

# Run integration tests (requires API keys)
uv run pytest tests/test_integration.py -v --run-integration
```

## Architecture

### Agent Structure

```
Wellness Coordinator (Claude Sonnet)
├── Exercise Coach (GPT-4o-mini)
├── Nutrition Coach (GPT-4o-mini)
└── Mindfulness Coach (GPT-4o-mini)
```

### Coaching Workflow

The system follows a three-phase approach:

1. **Discovery** - Assessment, data gathering, understanding user context
2. **Planning** - Goal setting, strategy development, resource identification
3. **Execution** - Implementation, check-ins, progress tracking

### Planning

Task planning uses the built-in `TodoListMiddleware` from deepagents, which provides `write_todos` and `read_todos` tools. See [AGENTS.md](AGENTS.md) for wellness-specific planning guidance.

**Why built-in middleware instead of custom tools?**

The deepagents framework explicitly recommends using standard middleware composition over reimplementing core components. The built-in `TodoListMiddleware`:
- Provides `write_todos` (full replacement semantics) and `read_todos` tools
- Injects planning guidance into the system prompt automatically
- Manages state persistence via LangGraph's `todos` key

For more details, see:
- [TodoListMiddleware Deep Wiki](https://deepwiki.com/langchain-ai/deepagents/2.4-planning-with-todolistmiddleware)
- [Deep Agents Examples](https://github.com/langchain-ai/deepagents/tree/master/examples) - See `deep_research` and `text-to-sql-agent` for patterns
- [Middleware Documentation](https://docs.langchain.com/oss/python/deepagents/middleware)

### Safety-First Design

The system prioritizes user safety:
- Stores allergies, medications, and medical conditions
- Checks safety context before any recommendations
- Never suggests anything conflicting with safety constraints
- Recommends healthcare providers when appropriate

## Project Structure

```
deephealth/
├── src/
│   ├── agents/          # Agent configurations
│   │   ├── coordinator.py
│   │   ├── exercise_coach.py
│   │   ├── nutrition_coach.py
│   │   └── mindfulness_coach.py
│   ├── tools/           # Agent tools
│   │   ├── memory.py    # User profile and safety tools
│   │   └── wellness.py  # Wellness guide tools
│   ├── prompts/         # System prompts
│   ├── state/           # State schemas
│   ├── memory/          # Memory store
│   └── config/          # Configuration
├── tests/               # Test suite
├── data/                # Wellness guide content
├── AGENTS.md            # Planning instructions for the agent
├── main.py              # CLI entry point
└── pyproject.toml       # Project configuration
```

## Development

### Key Files

- `src/agents/coordinator.py` - Main agent creation
- `src/prompts/coordinator.py` - Coordinator system prompt
- `src/tools/memory.py` - User profile and safety tools
- `AGENTS.md` - Instructions for the agent on planning workflow

### Adding New Tools

Tools are defined in `src/tools/` and registered in the coordinator's tool list in `src/agents/coordinator.py`.

## Learning Resources

### Deep Agents Framework

- [Deep Agents GitHub](https://github.com/langchain-ai/deepagents) - Main repository
- [Deep Wiki Documentation](https://deepwiki.com/langchain-ai/deepagents) - Comprehensive guides
- [LangGraph Integration](https://docs.langchain.com/oss/python/langgraph) - State management

### Examples to Study

| Example | Pattern Demonstrated |
|---------|---------------------|
| [deep_research](https://github.com/langchain-ai/deepagents/tree/master/examples/deep_research) | Multi-step web research with `write_todos` + parallel sub-agents |
| [text-to-sql-agent](https://github.com/langchain-ai/deepagents/tree/master/examples/text-to-sql-agent) | `write_todos` + skill-based decomposition |
| [content-builder-agent](https://github.com/langchain-ai/deepagents/tree/master/examples/content-builder-agent) | Skills + AGENTS.md for implicit planning |
| [ralph_mode](https://github.com/langchain-ai/deepagents/tree/master/examples/ralph_mode) | Autonomous looping with filesystem persistence |

See the [examples README](https://github.com/langchain-ai/deepagents/tree/master/examples) for the full list.

### When to Use Built-in vs Custom Planning

| Use Built-in When | Consider Custom When |
|-------------------|---------------------|
| Standard task tracking | Non-standard state shapes |
| Simple status (pending/in_progress/completed) | Complex state machines |
| Single-agent workflows | Cross-agent state sharing |
| Learning/intro projects | Production with specific requirements |
