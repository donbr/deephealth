"""Domain-specific wellness tools.

This module provides tools for accessing and searching the wellness guide,
which contains comprehensive information about exercise, nutrition, sleep,
stress management, and healthy habits.
"""

from pathlib import Path
from langchain_core.tools import tool


# Path to the wellness guide
WELLNESS_GUIDE_PATH = Path(__file__).parent.parent.parent / "data" / "HealthWellnessGuide.txt"


@tool
def read_wellness_guide(section: str = "") -> str:
    """Read the wellness guide or a specific section.

    The wellness guide contains comprehensive information about:
    - Part 1: Exercise and Movement
    - Part 2: Nutrition and Diet
    - Part 3: Sleep and Recovery
    - Part 4: Stress Management and Mental Wellness
    - Part 5: Building Healthy Habits
    - Part 6: Common Health Concerns
    - Part 7: Lifestyle and Wellness
    - Appendix: Quick Reference Guides

    Args:
        section: Optional section to read (e.g., "exercise", "nutrition", "sleep",
                "stress", "habits", "health concerns", "lifestyle", "appendix").
                Leave empty to get the full guide.

    Returns:
        The requested content from the wellness guide.
    """
    if not WELLNESS_GUIDE_PATH.exists():
        return "Wellness guide not found. Please ensure HealthWellnessGuide.txt exists in the data directory."

    content = WELLNESS_GUIDE_PATH.read_text()

    if not section:
        # Return full guide (but truncated for context management)
        lines = content.split("\n")
        if len(lines) > 100:
            return "\n".join(lines[:100]) + "\n\n[Guide truncated. Use a specific section for detailed information.]"
        return content

    # Section mapping
    section_map = {
        "exercise": "PART 1: EXERCISE AND MOVEMENT",
        "nutrition": "PART 2: NUTRITION AND DIET",
        "sleep": "PART 3: SLEEP AND RECOVERY",
        "stress": "PART 4: STRESS MANAGEMENT AND MENTAL WELLNESS",
        "habits": "PART 5: BUILDING HEALTHY HABITS",
        "health concerns": "PART 6: COMMON HEALTH CONCERNS",
        "lifestyle": "PART 7: LIFESTYLE AND WELLNESS",
        "appendix": "APPENDIX: QUICK REFERENCE GUIDES",
    }

    section_lower = section.lower()
    if section_lower not in section_map:
        return f"Unknown section '{section}'. Available sections: {', '.join(section_map.keys())}"

    # Find the section
    start_marker = section_map[section_lower]
    lines = content.split("\n")

    start_idx = None
    end_idx = len(lines)

    for i, line in enumerate(lines):
        if start_marker in line:
            start_idx = i
        elif start_idx is not None and line.startswith("PART") and i > start_idx:
            end_idx = i
            break
        elif start_idx is not None and line.startswith("APPENDIX") and i > start_idx:
            end_idx = i
            break

    if start_idx is None:
        return f"Section '{section}' not found in the wellness guide."

    return "\n".join(lines[start_idx:end_idx])


@tool
def search_wellness_guide(query: str) -> str:
    """Search the wellness guide for specific topics.

    Args:
        query: Search term or phrase (e.g., "back pain", "sleep hygiene",
               "stress relief", "meal planning")

    Returns:
        Relevant excerpts from the wellness guide containing the search term.
    """
    if not WELLNESS_GUIDE_PATH.exists():
        return "Wellness guide not found."

    content = WELLNESS_GUIDE_PATH.read_text()
    lines = content.split("\n")

    # Find matching lines with context
    matches = []
    query_lower = query.lower()

    for i, line in enumerate(lines):
        if query_lower in line.lower():
            # Get context (2 lines before and after)
            start = max(0, i - 2)
            end = min(len(lines), i + 3)
            context = lines[start:end]
            matches.append("\n".join(context))

    if not matches:
        return f"No results found for '{query}' in the wellness guide."

    # Deduplicate and limit results
    unique_matches = []
    seen = set()
    for match in matches:
        if match not in seen:
            seen.add(match)
            unique_matches.append(match)
        if len(unique_matches) >= 5:
            break

    result = [f"=== Search results for '{query}' ===\n"]
    for i, match in enumerate(unique_matches, 1):
        result.append(f"--- Result {i} ---")
        result.append(match)
        result.append("")

    return "\n".join(result)


@tool
def get_exercise_recommendation(
    concern: str,
    fitness_level: str = "beginner",
    time_available: int = 20
) -> str:
    """Get exercise recommendations for a specific concern.

    Args:
        concern: The issue to address (e.g., "lower back pain", "neck tension",
                "stress", "general fitness")
        fitness_level: User's fitness level (beginner, intermediate, advanced)
        time_available: Minutes available for exercise

    Returns:
        Tailored exercise recommendations based on the concern and constraints.
    """
    # Search the guide for relevant exercises
    guide_content = search_wellness_guide.invoke({"query": concern})

    recommendation = f"""=== Exercise Recommendation ===
Concern: {concern}
Fitness Level: {fitness_level}
Time Available: {time_available} minutes

Based on the wellness guide:
{guide_content}

IMPORTANT REMINDERS:
- Start slowly and listen to your body
- Stop if you experience pain (different from discomfort)
- Consult a healthcare provider for persistent issues
- Modify exercises as needed for your fitness level
"""
    return recommendation


@tool
def get_quick_reference(topic: str) -> str:
    """Get quick reference information from the appendix.

    Args:
        topic: Topic to look up (e.g., "stress relief", "energy boosters",
               "sleep checklist", "daily wellness")

    Returns:
        Quick reference guide for the topic.
    """
    appendix = read_wellness_guide.invoke({"section": "appendix"})

    topic_lower = topic.lower()
    lines = appendix.split("\n")

    # Find the relevant quick reference
    in_topic = False
    result = []

    for line in lines:
        if topic_lower in line.lower() and ":" in line:
            in_topic = True
            result.append(line)
        elif in_topic:
            if line.strip() and not line.strip().startswith("Sleep") and not line.strip().startswith("Quick") and not line.strip().startswith("Daily"):
                result.append(line)
            elif line.strip().endswith(":"):
                break

    if not result:
        return f"No quick reference found for '{topic}'. Try: 'stress relief', 'energy boosters', 'sleep checklist', or 'daily wellness'"

    return "\n".join(result)
