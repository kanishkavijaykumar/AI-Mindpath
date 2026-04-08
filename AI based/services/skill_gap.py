"""
Skill gap analysis service.
Identifies missing and weak skills based on career goals.
"""

from sqlalchemy.orm import Session
from models.models import User, Skill, UserSkill
from config import CAREER_PATHS


def analyze_skill_gap(db: Session, user_id: int) -> dict:
    """
    Analyze skill gaps for a user based on their career goal.
    
    Args:
        db: Database session
        user_id: User ID
        
    Returns:
        Dictionary containing:
        - current_skills: List of skills user has
        - missing_skills: Skills required but not assessed
        - weak_skills: Skills at Beginner level
        - recommended_skills: Next skills to learn
    """
    # Get user
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise ValueError("User not found")
    
    # Get required skills for career goal
    required_skills = []
    if user.career_goal and user.career_goal in CAREER_PATHS:
        required_skills = CAREER_PATHS[user.career_goal]
    
    # Get user's current skills
    user_skills = db.query(UserSkill).filter(
        UserSkill.user_id == user_id
    ).all()
    
    user_skill_names = {skill.skill.name for skill in user_skills}
    weak_skills = [skill for skill in user_skills if skill.level == "Beginner"]
    
    # Identify missing skills
    missing_skills = []
    if required_skills:
        for skill_name in required_skills:
            if skill_name not in user_skill_names:
                skill = db.query(Skill).filter(Skill.name == skill_name).first()
                if skill:
                    missing_skills.append(skill)
    
    return {
        "user_id": user_id,
        "current_skills": user_skills,
        "missing_skills": missing_skills,
        "weak_skills": weak_skills,
        "career_goal": user.career_goal,
        "total_skills_needed": len(required_skills),
        "skills_acquired": len(user_skill_names),
    }


def get_skill_recommendations(db: Session, user_id: int) -> list:
    """
    Get personalized skill recommendations based on gap analysis.
    
    Args:
        db: Database session
        user_id: User ID
        
    Returns:
        List of recommended skills to learn next
    """
    gap_analysis = analyze_skill_gap(db, user_id)
    
    # Prioritize: missing skills first, then weak skills
    recommendations = gap_analysis["missing_skills"][:]
    
    # Add weak skills if no missing skills
    if not recommendations:
        recommendations = [skill.skill for skill in gap_analysis["weak_skills"]]
    
    return recommendations
