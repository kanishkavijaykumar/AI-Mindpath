"""
Pydantic schemas for request/response validation.
Used for API input validation and response serialization.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional, Any
from datetime import datetime


# ==================== User Schemas ====================
class UserCreate(BaseModel):
    """Schema for user registration."""
    name: str = Field(..., min_length=2, max_length=255)
    email: EmailStr
    password: str = Field(..., min_length=8)
    career_goal: Optional[str] = Field(None, max_length=500)


class UserLogin(BaseModel):
    """Schema for user login."""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """Schema for user response."""
    id: int
    name: str
    email: str
    career_goal: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# ==================== Skill Schemas ====================
class SkillResponse(BaseModel):
    """Schema for skill response."""
    id: int
    name: str
    description: Optional[str]

    class Config:
        from_attributes = True


class UserSkillResponse(BaseModel):
    """Schema for user's skill level and score."""
    id: int
    user_id: int
    skill_id: int
    level: str  # Beginner, Intermediate, Advanced
    score: float
    assessed_at: datetime

    class Config:
        from_attributes = True


# ==================== Quiz Schemas ====================
class QuestionResponse(BaseModel):
    """Schema for quiz question response."""
    id: int
    quiz_id: int
    question_text: str
    options: str  # JSON string
    correct_answer: str
    order: int

    class Config:
        from_attributes = True


class QuizResponse(BaseModel):
    """Schema for quiz with questions."""
    id: int
    skill_id: int
    difficulty_level: str
    title: str
    questions: List[QuestionResponse]

    class Config:
        from_attributes = True


class QuizSubmission(BaseModel):
    """Schema for quiz submission."""
    quiz_id: int
    user_id: int
    answers: List[str]  # User's answers for each question


class QuizResultResponse(BaseModel):
    """Schema for quiz result response."""
    id: int
    user_id: int
    quiz_id: int
    score: float
    completed_at: datetime

    class Config:
        from_attributes = True


# ==================== Learning Path Schemas ====================
class LearningPathStep(BaseModel):
    """Schema for a single learning path step."""
    skill_id: int
    skill_name: str
    level: str
    resource_id: Optional[int]
    estimated_hours: Optional[float]


class LearningPathResponse(BaseModel):
    """Schema for learning path response."""
    id: int
    user_id: int
    steps: List[LearningPathStep]
    current_step: int
    completed: bool
    created_at: datetime
    updated_at: datetime


class LearningPathGenerationRequest(BaseModel):
    """Schema for generating a learning path."""
    user_id: int


# ==================== Resource Schemas ====================
class ResourceResponse(BaseModel):
    """Schema for learning resource response."""
    id: int
    skill_id: int
    title: str
    link: str
    level: str
    resource_type: str
    description: Optional[str]

    class Config:
        from_attributes = True


# ==================== Progress Schemas ====================
class ProgressResponse(BaseModel):
    """Schema for user progress response."""
    id: int
    user_id: int
    completed_items: int
    total_items: int
    percentage: float
    last_updated: datetime

    class Config:
        from_attributes = True


class ProgressUpdate(BaseModel):
    """Schema for updating progress."""
    user_id: int
    increment: int = 1  # Number of items completed


# ==================== Skill Gap Analysis Schemas ====================
class SkillGapResponse(BaseModel):
    """Schema for skill gap analysis response."""
    user_id: int
    current_skills: List[UserSkillResponse]
    missing_skills: List[SkillResponse]
    weak_skills: List[UserSkillResponse]  # Beginner level skills
    recommended_path: Optional[str]


# ==================== Authentication Schemas ====================
class TokenResponse(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str
    user_id: int
    user_email: str


# ==================== Error Response Schema ====================
class ErrorResponse(BaseModel):
    """Schema for error responses."""
    detail: str
    error_code: Optional[str] = None
