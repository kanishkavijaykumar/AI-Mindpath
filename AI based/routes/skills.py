"""
Skill management and gap analysis endpoints.
Provides skill assessment and gap analysis capabilities.
"""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import User, Skill, UserSkill
from schemas import SkillResponse, UserSkillResponse, SkillGapResponse
from services.skill_gap import analyze_skill_gap, get_skill_recommendations

router = APIRouter(prefix="/api/skills", tags=["Skills"])


@router.get("/all", response_model=list[SkillResponse])
def get_all_skills(db: Session = Depends(get_db)):
    """
    Get all available skills in the platform.

    Returns: List of all skills
    """
    skills = db.query(Skill).all()
    return skills


@router.get("/user/{user_id}", response_model=list[UserSkillResponse])
def get_user_skills(user_id: int, db: Session = Depends(get_db)):
    """
    Get all skills assessed for a user.
    
    - **user_id**: User ID

    Returns: List of user's assessed skills with levels and scores
    """
    # Validate user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user_skills = db.query(UserSkill).filter(
        UserSkill.user_id == user_id
    ).all()
    
    return user_skills


@router.get("/gap-analysis/{user_id}")
def get_skill_gap_analysis(user_id: int, db: Session = Depends(get_db)):
    """
    Analyze skill gaps for a user based on their career goal.
    
    - **user_id**: User ID

    Returns: Detailed skill gap analysis with missing and weak skills
    """
    # Validate user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    try:
        gap_analysis = analyze_skill_gap(db, user_id)
        
        # Format response
        return {
            "user_id": gap_analysis["user_id"],
            "career_goal": gap_analysis["career_goal"],
            "current_skills": [
                {
                    "skill_id": skill.skill_id,
                    "skill_name": skill.skill.name,
                    "level": skill.level,
                    "score": skill.score,
                }
                for skill in gap_analysis["current_skills"]
            ],
            "missing_skills": [
                {
                    "skill_id": skill.id,
                    "skill_name": skill.name,
                }
                for skill in gap_analysis["missing_skills"]
            ],
            "weak_skills": [
                {
                    "skill_id": skill.skill_id,
                    "skill_name": skill.skill.name,
                    "level": skill.level,
                    "score": skill.score,
                }
                for skill in gap_analysis["weak_skills"]
            ],
            "total_skills_needed": gap_analysis["total_skills_needed"],
            "skills_acquired": gap_analysis["skills_acquired"],
            "progress_percentage": (
                (gap_analysis["skills_acquired"] / gap_analysis["total_skills_needed"] * 100)
                if gap_analysis["total_skills_needed"] > 0 else 0
            ),
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/recommendations/{user_id}")
def get_skill_recommendations_endpoint(user_id: int, db: Session = Depends(get_db)):
    """
    Get personalized skill recommendations for a user.
    
    - **user_id**: User ID

    Returns: List of recommended skills to learn next
    """
    # Validate user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    try:
        recommendations = get_skill_recommendations(db, user_id)
        
        return {
            "user_id": user_id,
            "recommended_skills": [
                {
                    "skill_id": skill.id,
                    "skill_name": skill.name,
                    "description": skill.description,
                }
                for skill in recommendations
            ],
            "count": len(recommendations),
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.get("/{skill_id}", response_model=SkillResponse)
def get_skill(skill_id: int, db: Session = Depends(get_db)):
    """
    Get details of a specific skill.
    
    - **skill_id**: Skill ID

    Returns: Skill details
    """
    skill = db.query(Skill).filter(Skill.id == skill_id).first()
    
    if not skill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    return skill
