"""Helper utilities for the wellness agent system."""

from datetime import datetime
from typing import List, Dict, Any


def format_assessment_report(
    user_id: str,
    assessment_data: Dict[str, Any]
) -> str:
    """Format a wellness assessment into a readable report.

    Args:
        user_id: User identifier
        assessment_data: Assessment data dictionary

    Returns:
        Formatted assessment report as markdown string
    """
    report = f"""# Wellness Assessment Report

**User:** {user_id}
**Date:** {datetime.now().strftime('%Y-%m-%d')}

## Current Situation
{assessment_data.get('current_situation', 'Not assessed')}

## Top Priorities
"""
    for i, priority in enumerate(assessment_data.get('top_priorities', []), 1):
        report += f"{i}. {priority}\n"

    report += """
## Strengths to Leverage
"""
    for strength in assessment_data.get('strengths', []):
        report += f"- {strength}\n"

    report += """
## Challenges to Address
"""
    for challenge in assessment_data.get('challenges', []):
        report += f"- {challenge}\n"

    report += """
## Recommended Focus Areas
"""
    for focus in assessment_data.get('recommended_focus', []):
        report += f"- {focus}\n"

    if 'confidence' in assessment_data:
        report += f"""
## Assessment Confidence
{assessment_data['confidence'] * 100:.0f}%
"""

    return report


def format_wellness_plan(
    user_id: str,
    plan_data: Dict[str, Any],
    duration_days: int = 30
) -> str:
    """Format a wellness plan into a readable document.

    Args:
        user_id: User identifier
        plan_data: Plan data dictionary
        duration_days: Plan duration in days

    Returns:
        Formatted wellness plan as markdown string
    """
    plan = f"""# {duration_days}-Day Wellness Plan

**User:** {user_id}
**Created:** {datetime.now().strftime('%Y-%m-%d')}
**Duration:** {duration_days} days

## Overview
{plan_data.get('overview', 'Custom wellness plan')}

## Goals
"""
    for goal in plan_data.get('goals', []):
        plan += f"- {goal}\n"

    plan += """
## Weekly Schedule
"""
    for week, activities in plan_data.get('weekly_schedule', {}).items():
        plan += f"\n### {week}\n"
        for activity in activities:
            plan += f"- {activity}\n"

    plan += """
## Success Metrics
"""
    for metric in plan_data.get('metrics', []):
        plan += f"- {metric}\n"

    plan += """
## Safety Reminders
- Always warm up before exercise
- Stay hydrated
- Listen to your body
- Consult healthcare provider for concerns
"""

    return plan


def format_progress_summary(
    user_id: str,
    milestones: List[Dict[str, Any]],
    period: str = "weekly"
) -> str:
    """Format a progress summary report.

    Args:
        user_id: User identifier
        milestones: List of milestone dictionaries
        period: Summary period (daily, weekly, monthly)

    Returns:
        Formatted progress summary as markdown string
    """
    summary = f"""# Progress Summary

**User:** {user_id}
**Period:** {period.capitalize()}
**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Milestones Achieved
"""
    if milestones:
        for milestone in milestones:
            domain = milestone.get('domain', 'general')
            title = milestone.get('milestone', 'Achievement')
            date = milestone.get('achieved_at', 'Unknown date')
            summary += f"- [{domain.upper()}] {title} ({date})\n"
    else:
        summary += "No milestones recorded for this period.\n"

    summary += """
## Recommendations
- Continue building on successes
- Address any challenges identified
- Maintain consistency with routines
- Celebrate progress!
"""

    return summary


def generate_user_id() -> str:
    """Generate a unique user identifier.

    Returns:
        Unique user ID string
    """
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    return f"user_{timestamp}"


def sanitize_input(text: str) -> str:
    """Sanitize user input for safety.

    Args:
        text: Raw user input

    Returns:
        Sanitized text
    """
    # Remove potentially harmful characters
    sanitized = text.strip()
    # Limit length to prevent abuse
    max_length = 10000
    if len(sanitized) > max_length:
        sanitized = sanitized[:max_length]
    return sanitized
