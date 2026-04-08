"""
Learning path generation service.
Creates personalized learning roadmaps for users.
"""

import json
from datetime import datetime
from sqlalchemy.orm import Session
from models.models import User, Skill, UserSkill, LearningPath, Resource
from services.skill_gap import analyze_skill_gap, get_skill_recommendations


def generate_learning_path(db: Session, user_id: int) -> LearningPath:
    """
    Generate a personalized learning path for a user based on skill gap analysis.
    
    Args:
        db: Database session
        user_id: User ID
        
    Returns:
        Generated LearningPath record
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise ValueError("User not found")
    
    # Get skill gap analysis
    gap_analysis = analyze_skill_gap(db, user_id)
    
    # Build learning path steps
    steps = []
    
    # Add steps for missing skills (Beginner level)
    for skill in gap_analysis["missing_skills"]:
        step = _create_learning_step(db, user_id, skill.id, "Beginner")
        steps.append(step)
    
    # Add steps for weak skills (Intermediate level)
    for user_skill in gap_analysis["weak_skills"]:
        step = _create_learning_step(db, user_id, user_skill.skill_id, "Intermediate")
        steps.append(step)
    
    # Add advanced steps for strong skills
    user_skills = db.query(UserSkill).filter(
        UserSkill.user_id == user_id,
        UserSkill.level.in_(["Intermediate", "Advanced"])
    ).all()
    
    for user_skill in user_skills:
        if user_skill.level == "Advanced":
            # Add advanced content for further specialization
            step = _create_learning_step(db, user_id, user_skill.skill_id, "Advanced")
            steps.append(step)
    
    # Create LearningPath record
    learning_path = LearningPath(
        user_id=user_id,
        steps=json.dumps(steps),
        current_step=0,
        completed=False,
    )
    
    db.add(learning_path)
    db.commit()
    db.refresh(learning_path)
    
    return learning_path


def _create_learning_step(db: Session, user_id: int, skill_id: int, level: str) -> dict:
    """
    Create a single learning path step.
    
    Args:
        db: Database session
        user_id: User ID
        skill_id: Skill ID
        level: Skill level (Beginner, Intermediate, Advanced)
        
    Returns:
        Dictionary representing a learning step
    """
    skill = db.query(Skill).filter(Skill.id == skill_id).first()
    
    # Find best resource for this level
    resource = db.query(Resource).filter(
        Resource.skill_id == skill_id,
        Resource.level == level
    ).first()
    
    # Estimate hours based on level
    hours_map = {
        "Beginner": 10.0,
        "Intermediate": 20.0,
        "Advanced": 30.0,
    }
    
    step = {
        "skill_id": skill_id,
        "skill_name": skill.name if skill else f"Skill {skill_id}",
        "level": level,
        "resource_id": resource.id if resource else None,
        "resource_title": resource.title if resource else "Self-study",
        "estimated_hours": hours_map.get(level, 15.0),
        "completed": False,
    }
    
    return step


def update_learning_path_progress(db: Session, learning_path_id: int) -> LearningPath:
    """
    Update learning path by moving to next step.
    
    Args:
        db: Database session
        learning_path_id: Learning path ID
        
    Returns:
        Updated LearningPath record
    """
    learning_path = db.query(LearningPath).filter(
        LearningPath.id == learning_path_id
    ).first()
    
    if not learning_path:
        raise ValueError("Learning path not found")
    
    steps = json.loads(learning_path.steps)
    
    # Move to next step
    if learning_path.current_step < len(steps) - 1:
        steps[learning_path.current_step]["completed"] = True
        learning_path.current_step += 1
        learning_path.steps = json.dumps(steps)
    else:
        # Mark as completed
        learning_path.completed = True
    
    learning_path.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(learning_path)
    
    return learning_path


def get_next_recommended_skills(db: Session, user_id: int, limit: int = 3) -> list:
    """
    Get the next recommended skills to learn.
    
    Args:
        db: Database session
        user_id: User ID
        limit: Maximum number of skills to return
        
    Returns:
        List of recommended skills
    """
    recommendations = get_skill_recommendations(db, user_id)
    return recommendations[:limit]
