"""
Skill assessment service.
Handles quiz scoring and skill level calculation.
"""

from config import SKILL_LEVELS


def calculate_skill_level(score: float) -> str:
    """
    Convert a quiz score (0-100) to a skill level.
    
    Args:
        score: Quiz score as a percentage (0-100)
        
    Returns:
        Skill level: "Beginner", "Intermediate", or "Advanced"
    """
    for level, (min_score, max_score) in SKILL_LEVELS.items():
        if min_score <= score < max_score:
            return level
    
    # Score >= 70 is Advanced
    return "Advanced"


def calculate_quiz_score(total_questions: int, correct_answers: int) -> float:
    """
    Calculate quiz score as a percentage.
    
    Args:
        total_questions: Total number of questions
        correct_answers: Number of correct answers
        
    Returns:
        Score as a percentage (0-100)
    """
    if total_questions == 0:
        return 0.0
    
    return (correct_answers / total_questions) * 100


def assess_user_skills(db, user_id: int, quiz_id: int, score: float):
    """
    Update or create user skill assessment based on quiz score.
    
    Args:
        db: Database session
        user_id: User ID
        quiz_id: Quiz ID
        score: Quiz score (0-100)
        
    Returns:
        Updated or created UserSkill record
    """
    from models.models import Quiz, UserSkill
    from sqlalchemy.orm import Session
    
    # Get quiz and its skill
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise ValueError("Quiz not found")
    
    # Calculate skill level
    skill_level = calculate_skill_level(score)
    
    # Find or create user skill record
    user_skill = db.query(UserSkill).filter(
        UserSkill.user_id == user_id,
        UserSkill.skill_id == quiz.skill_id
    ).first()
    
    if user_skill:
        # Update existing record
        user_skill.level = skill_level
        user_skill.score = score
    else:
        # Create new record
        user_skill = UserSkill(
            user_id=user_id,
            skill_id=quiz.skill_id,
            level=skill_level,
            score=score
        )
        db.add(user_skill)
    
    db.commit()
    db.refresh(user_skill)
    return user_skill
