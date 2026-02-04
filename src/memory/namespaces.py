"""Memory namespace strategy for the wellness agent system.

Memory namespace organization for the Deep Health Wellness system.

User-specific namespaces:
- (user_id, "profile")      - Demographics, preferences, communication style
- (user_id, "safety")       - CRITICAL: Allergies, medications, conditions
- (user_id, "goals")        - Short, medium, long-term wellness goals
- (user_id, "progress")     - Milestones achieved, metrics history

Domain-specific namespaces (per user):
- (user_id, "domain_exercise")    - Fitness level, workout history
- (user_id, "domain_nutrition")   - Dietary preferences, meal history
- (user_id, "domain_mindfulness") - Practice history, stress patterns

Shared namespaces:
- ("wellness", "patterns")   - Learned patterns across users (anonymized)
- ("wellness", "resources")  - Curated articles and exercises
"""

from typing import Tuple


def get_user_namespace(user_id: str, category: str) -> Tuple[str, str]:
    """Get namespace for user-specific data.

    Args:
        user_id: Unique user identifier
        category: Category of data (profile, safety, goals, progress)

    Returns:
        Tuple namespace for the memory store
    """
    return (user_id, category)


def get_domain_namespace(user_id: str, domain: str) -> Tuple[str, str]:
    """Get namespace for domain-specific user data.

    Args:
        user_id: Unique user identifier
        domain: Wellness domain (exercise, nutrition, mindfulness)

    Returns:
        Tuple namespace for the memory store
    """
    return (user_id, f"domain_{domain}")


def get_safety_namespace(user_id: str) -> Tuple[str, str]:
    """Get namespace for critical safety information.

    IMPORTANT: Safety information (allergies, medications, conditions)
    should be checked before ANY recommendation.

    Args:
        user_id: Unique user identifier

    Returns:
        Tuple namespace for safety data
    """
    return (user_id, "safety")


def get_shared_namespace(category: str) -> Tuple[str, str]:
    """Get namespace for shared wellness resources.

    Args:
        category: Category of shared data (patterns, resources)

    Returns:
        Tuple namespace for shared data
    """
    return ("wellness", category)
