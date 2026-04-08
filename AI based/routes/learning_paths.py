"""
Learning path endpoints.
Handles personalized learning path generation and management.
"""

import json
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import User, LearningPath, Progress
from schemas import LearningPathResponse, LearningPathGenerationRequest
from services.learning_path import (
    generate_learning_path,
    update_learning_path_progress,
)
from services.progress_tracking import set_total_items

router = APIRouter(prefix="/api/learning-paths", tags=["Learning Paths"])


@router.post("/generate-path", response_model=LearningPathResponse)
def generate_learning_path_endpoint(
    request: LearningPathGenerationRequest,
    db: Session = Depends(get_db)
):
    """
    Generate a personalized learning path for a user.
    
    - **user_id**: User ID to generate path for

    Returns: Generated learning path with steps
    """
    # Validate user exists
    user = db.query(User).filter(User.id == request.user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    try:
        # Generate the learning path
        learning_path = generate_learning_path(db, request.user_id)
        
        # Set total items in progress tracker
        steps = json.loads(learning_path.steps)
        set_total_items(db, request.user_id, len(steps))
        
        return learning_path
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to generate learning path: {str(e)}"
        )


@router.get("/learning-path/{user_id}", response_model=LearningPathResponse)
def get_learning_path(user_id: int, db: Session = Depends(get_db)):
    """
    Get user's current learning path.
    
    - **user_id**: User ID

    Returns: User's learning path with steps
    """
    # Validate user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Get latest learning path
    learning_path = db.query(LearningPath).filter(
        LearningPath.user_id == user_id
    ).order_by(LearningPath.created_at.desc()).first()
    
    if not learning_path:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No learning path found. Generate one first."
        )
    
    return learning_path


@router.post("/complete-step/{learning_path_id}", response_model=LearningPathResponse)
def complete_learning_step(
    learning_path_id: int,
    db: Session = Depends(get_db)
):
    """
    Mark a step as completed and move to next step.
    
    - **learning_path_id**: Learning path ID

    Returns: Updated learning path
    """
    try:
        updated_path = update_learning_path_progress(db, learning_path_id)
        return updated_path
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.get("/progress/{user_id}")
def get_learning_progress(user_id: int, db: Session = Depends(get_db)):
    """
    Get user's learning progress summary.
    
    - **user_id**: User ID

    Returns: Progress statistics
    """
    learning_path = db.query(LearningPath).filter(
        LearningPath.user_id == user_id
    ).order_by(LearningPath.created_at.desc()).first()
    
    progress = db.query(Progress).filter(
        Progress.user_id == user_id
    ).first()
    
    if not learning_path:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No learning path found"
        )
    
    steps = json.loads(learning_path.steps)
    completed_steps = sum(1 for step in steps if step.get("completed", False))
    
    return {
        "user_id": user_id,
        "learning_path_id": learning_path.id,
        "total_steps": len(steps),
        "completed_steps": completed_steps,
        "current_step": learning_path.current_step,
        "path_completed": learning_path.completed,
        "progress_percentage": progress.percentage if progress else 0.0,
    }
