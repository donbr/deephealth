"""Pydantic models for structured outputs in the wellness agent system."""

from typing import Optional
from pydantic import BaseModel, Field


class WellnessAssessment(BaseModel):
    """Structured output for wellness assessment.

    Used for initial user assessment and progress evaluations.
    """
    current_situation: str = Field(
        description="Summary of current wellness situation"
    )
    top_priorities: list[str] = Field(
        description="Top 3 wellness priorities identified"
    )
    strengths: list[str] = Field(
        description="Key wellness strengths to leverage"
    )
    challenges: list[str] = Field(
        description="Primary wellness challenges to address"
    )
    recommended_focus: list[str] = Field(
        description="Recommended wellness domains to focus on"
    )
    confidence: float = Field(
        ge=0.0, le=1.0,
        description="Confidence in assessment (0.0-1.0)"
    )


class UserSafetyProfile(BaseModel):
    """Critical safety information that must always be considered.

    IMPORTANT: This information must be checked before ANY recommendation
    involving food, exercise, or lifestyle changes.
    """
    allergies: list[str] = Field(
        default_factory=list,
        description="Food and environmental allergies"
    )
    medications: list[str] = Field(
        default_factory=list,
        description="Current medications that may have interactions"
    )
    medical_conditions: list[str] = Field(
        default_factory=list,
        description="Medical conditions requiring accommodation"
    )
    dietary_restrictions: list[str] = Field(
        default_factory=list,
        description="Dietary restrictions (religious, ethical, medical)"
    )
    physical_limitations: list[str] = Field(
        default_factory=list,
        description="Physical limitations affecting exercise"
    )
    emergency_contact: Optional[str] = Field(
        default=None,
        description="Emergency contact information"
    )


class UserGoals(BaseModel):
    """User's wellness goals organized by timeframe."""
    short_term: list[str] = Field(
        default_factory=list,
        description="Goals for the next 30 days"
    )
    medium_term: list[str] = Field(
        default_factory=list,
        description="Goals for the next 90 days"
    )
    long_term: list[str] = Field(
        default_factory=list,
        description="Goals for 6 months and beyond"
    )
    primary_motivation: str = Field(
        default="",
        description="User's primary motivation for wellness journey"
    )


class ExerciseRecommendation(BaseModel):
    """Structured exercise recommendation from the exercise coach."""
    exercise_name: str = Field(description="Name of the exercise")
    description: str = Field(description="How to perform the exercise")
    duration_minutes: int = Field(description="Recommended duration in minutes")
    intensity: str = Field(description="low, moderate, or high intensity")
    equipment_needed: list[str] = Field(
        default_factory=list,
        description="Equipment required"
    )
    modifications: list[str] = Field(
        default_factory=list,
        description="Modifications for different fitness levels"
    )
    safety_notes: list[str] = Field(
        default_factory=list,
        description="Safety considerations"
    )


class MealSuggestion(BaseModel):
    """Structured meal suggestion from the nutrition coach."""
    meal_name: str = Field(description="Name of the meal")
    meal_type: str = Field(description="breakfast, lunch, dinner, or snack")
    ingredients: list[str] = Field(description="List of ingredients")
    preparation_time_minutes: int = Field(description="Prep time in minutes")
    nutritional_highlights: list[str] = Field(
        description="Key nutritional benefits"
    )
    allergen_warnings: list[str] = Field(
        default_factory=list,
        description="Common allergens present"
    )
    substitutions: list[str] = Field(
        default_factory=list,
        description="Possible ingredient substitutions"
    )


class MindfulnessExercise(BaseModel):
    """Structured mindfulness exercise from the mindfulness coach."""
    exercise_name: str = Field(description="Name of the exercise")
    exercise_type: str = Field(
        description="meditation, breathing, visualization, or body scan"
    )
    duration_minutes: int = Field(description="Recommended duration in minutes")
    instructions: list[str] = Field(description="Step-by-step instructions")
    best_time: str = Field(description="Best time of day to practice")
    benefits: list[str] = Field(description="Expected benefits")
