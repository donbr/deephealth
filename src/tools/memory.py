"""Memory tools for user profile, safety context, and domain information.

This module provides tools for persistent storage of:
- User profiles (demographics, preferences)
- Safety context (allergies, medications, conditions) - CRITICAL
- Domain-specific information (exercise, nutrition, mindfulness)
- Progress milestones
"""

from datetime import datetime
from langchain_core.tools import tool

from ..memory.store import get_memory_store
from ..memory.namespaces import (
    get_user_namespace,
    get_domain_namespace,
    get_safety_namespace,
)


@tool
def get_user_profile(user_id: str) -> str:
    """Get comprehensive user profile from memory.

    Args:
        user_id: User identifier

    Returns:
        Formatted user profile including demographics, goals, and preferences.
    """
    store = get_memory_store()
    sections = ["profile", "goals", "preferences"]
    result = [f"=== Profile for {user_id} ==="]

    for section in sections:
        namespace = get_user_namespace(user_id, section)
        items = list(store.search(namespace))
        if items:
            result.append(f"\n[{section.upper()}]")
            for item in items:
                value = item.value.get("value", item.value) if isinstance(item.value, dict) else item.value
                result.append(f"  {item.key}: {value}")

    return "\n".join(result) if len(result) > 1 else f"No profile found for {user_id}"


@tool
def save_to_profile(user_id: str, category: str, key: str, value: str) -> str:
    """Save information to user profile.

    Args:
        user_id: User identifier
        category: Category (profile, goals, preferences, progress)
        key: Data key (e.g., "name", "age", "communication_style")
        value: Data value

    Returns:
        Confirmation message
    """
    store = get_memory_store()
    namespace = get_user_namespace(user_id, category)
    store.put(namespace, key, {"value": value, "updated_at": datetime.now().isoformat()})
    return f"Saved {key} to {category} for {user_id}"


@tool
def get_safety_context(user_id: str) -> str:
    """Get critical safety information for a user.

    CRITICAL: This information MUST be checked before ANY recommendation
    involving food, exercise, or lifestyle changes.

    Args:
        user_id: User identifier

    Returns:
        Formatted safety context including allergies, medications, conditions.
    """
    store = get_memory_store()
    namespace = get_safety_namespace(user_id)
    items = list(store.search(namespace))

    if not items:
        return f"No safety information recorded for {user_id}. Ask about allergies, medications, and health conditions."

    result = [f"=== SAFETY CONTEXT for {user_id} ==="]
    result.append("CRITICAL: Consider this information before ALL recommendations.\n")

    for item in items:
        value = item.value.get("value", item.value) if isinstance(item.value, dict) else item.value
        key_formatted = item.key.replace("_", " ").upper()
        result.append(f"[{key_formatted}]")
        result.append(f"  {value}")

    return "\n".join(result)


@tool
def save_safety_info(user_id: str, safety_type: str, info: str) -> str:
    """Save critical safety information.

    IMPORTANT: Use this for allergies, medications, and medical conditions
    that must be considered before making recommendations.

    Args:
        user_id: User identifier
        safety_type: Type of safety info (allergies, medications, conditions,
                    dietary_restrictions, physical_limitations)
        info: The safety information to save

    Returns:
        Confirmation message
    """
    store = get_memory_store()
    namespace = get_safety_namespace(user_id)
    store.put(namespace, safety_type, {
        "value": info,
        "updated_at": datetime.now().isoformat(),
        "critical": True
    })
    return f"Saved {safety_type} to safety context for {user_id}. This will be checked before all recommendations."


@tool
def save_domain_info(user_id: str, domain: str, key: str, value: str) -> str:
    """Save domain-specific information.

    Args:
        user_id: User identifier
        domain: Wellness domain (exercise, nutrition, mindfulness)
        key: Data key (e.g., "fitness_level", "dietary_preferences", "stress_triggers")
        value: Data value

    Returns:
        Confirmation message
    """
    valid_domains = ["exercise", "nutrition", "mindfulness"]
    if domain not in valid_domains:
        return f"Invalid domain. Use one of: {', '.join(valid_domains)}"

    store = get_memory_store()
    namespace = get_domain_namespace(user_id, domain)
    store.put(namespace, key, {"value": value, "updated_at": datetime.now().isoformat()})
    return f"Saved {key} to {domain} domain for {user_id}"


@tool
def get_domain_info(user_id: str, domain: str) -> str:
    """Get domain-specific information for a user.

    Args:
        user_id: User identifier
        domain: Wellness domain (exercise, nutrition, mindfulness)

    Returns:
        Domain-specific information
    """
    valid_domains = ["exercise", "nutrition", "mindfulness"]
    if domain not in valid_domains:
        return f"Invalid domain. Use one of: {', '.join(valid_domains)}"

    store = get_memory_store()
    namespace = get_domain_namespace(user_id, domain)
    items = list(store.search(namespace))

    if not items:
        return f"No {domain} information found for {user_id}"

    result = [f"=== {domain.upper()} Domain for {user_id} ==="]
    for item in items:
        value = item.value.get("value", item.value) if isinstance(item.value, dict) else item.value
        result.append(f"  {item.key}: {value}")

    return "\n".join(result)


@tool
def log_milestone(user_id: str, domain: str, milestone: str, details: str) -> str:
    """Log a milestone achievement.

    Args:
        user_id: User identifier
        domain: Wellness domain where milestone was achieved
        milestone: Brief milestone description
        details: Detailed description

    Returns:
        Confirmation message
    """
    store = get_memory_store()
    namespace = get_user_namespace(user_id, "progress")
    milestone_id = f"milestone_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    store.put(namespace, milestone_id, {
        "domain": domain,
        "milestone": milestone,
        "details": details,
        "achieved_at": datetime.now().isoformat(),
    })

    return f"Logged milestone: {milestone} in {domain} domain"
