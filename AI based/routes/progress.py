"""
Progress tracking endpoints.
Manages user learning progress and statistics.
"""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import User, Progress
from schemas import ProgressResponse, ProgressUpdate
from services.progress_tracking import (
    update_user_progress,
    reset_user_progress,
)

router = APIRouter(prefix="/api/progress", tags=["Progress"])


@router.get("/{user_id}", response_model=ProgressResponse)
def get_user_progress(user_id: int, db: Session = Depends(get_db)):
    """
    Get user's overall learning progress.
    
    - **user_id**: User ID

    Returns: Progress statistics including percentage and completed items
    """
    # Validate user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    progress = db.query(Progress).filter(
        Progress.user_id == user_id
    ).first()
    
    if not progress:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No progress record found. Complete learning activities first."
        )
    
    return progress


@router.post("/update", response_model=ProgressResponse)
def update_progress(
    progress_update: ProgressUpdate,
    db: Session = Depends(get_db)
):
    """
    Update user progress by completing items.
    
    - **user_id**: User ID
    - **increment**: Number of items completed (default: 1)

    Returns: Updated progress
    """
    # Validate user exists
    user = db.query(User).filter(User.id == progress_update.user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    try:
        updated_progress = update_user_progress(
            db,
            progress_update.user_id,
            progress_update.increment
        )
        return updated_progress
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update progress: {str(e)}"
        )


@router.post("/reset/{user_id}", response_model=ProgressResponse)
def reset_progress(user_id: int, db: Session = Depends(get_db)):
    """
    Reset user progress to zero.
    
    - **user_id**: User ID

    Returns: Reset progress
    """
    # Validate user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    try:
        reset_progress_record = reset_user_progress(db, user_id)
        return reset_progress_record
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to reset progress: {str(e)}"
        )


@router.get("/summary/{user_id}")
def get_progress_summary(user_id: int, db: Session = Depends(get_db)):
    """
    Get detailed progress summary for a user.
    
    - **user_id**: User ID

    Returns: Comprehensive progress statistics
    """
    # Validate user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    progress = db.query(Progress).filter(
        Progress.user_id == user_id
    ).first()
    
    if not progress:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No progress record found"
        )
    
    return {
        "user_id": user_id,
        "user_name": user.name,
        "user_email": user.email,
        "completed_items": progress.completed_items,
        "total_items": progress.total_items,
        "percentage": progress.percentage,
        "status": "In Progress" if progress.percentage < 100 else "Completed",
        "items_remaining": progress.total_items - progress.completed_items,
        "last_updated": progress.last_updated,
    }
