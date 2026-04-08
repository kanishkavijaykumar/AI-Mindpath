"""
Progress tracking service.
Manages user progress and completion tracking.
"""

from sqlalchemy.orm import Session
from models.models import Progress, User
from datetime import datetime


def calculate_progress_percentage(completed_items: int, total_items: int) -> float:
    """
    Calculate progress percentage.
    
    Args:
        completed_items: Number of completed items
        total_items: Total number of items
        
    Returns:
        Progress percentage (0-100)
    """
    if total_items == 0:
        return 0.0
    
    return (completed_items / total_items) * 100


def update_user_progress(db: Session, user_id: int, increment: int = 1) -> Progress:
    """
    Update user progress by incrementing completed items.
    
    Args:
        db: Database session
        user_id: User ID
        increment: Number of items to add (default: 1)
        
    Returns:
        Updated Progress record
    """
    # Get or create progress record
    progress = db.query(Progress).filter(Progress.user_id == user_id).first()
    
    if not progress:
        progress = Progress(
            user_id=user_id,
            completed_items=0,
            total_items=0,
            percentage=0.0,
        )
        db.add(progress)
    
    # Update completed items
    progress.completed_items += increment
    
    # Calculate new percentage
    if progress.total_items > 0:
        progress.percentage = calculate_progress_percentage(
            progress.completed_items,
            progress.total_items
        )
    
    progress.last_updated = datetime.utcnow()
    db.commit()
    db.refresh(progress)
    
    return progress


def set_total_items(db: Session, user_id: int, total_items: int) -> Progress:
    """
    Set the total number of items for a user's learning path.
    
    Args:
        db: Database session
        user_id: User ID
        total_items: Total number of items in learning path
        
    Returns:
        Updated Progress record
    """
    progress = db.query(Progress).filter(Progress.user_id == user_id).first()
    
    if not progress:
        progress = Progress(
            user_id=user_id,
            completed_items=0,
            total_items=total_items,
            percentage=0.0,
        )
        db.add(progress)
    else:
        progress.total_items = total_items
    
    # Recalculate percentage
    progress.percentage = calculate_progress_percentage(
        progress.completed_items,
        progress.total_items
    )
    
    progress.last_updated = datetime.utcnow()
    db.commit()
    db.refresh(progress)
    
    return progress


def reset_user_progress(db: Session, user_id: int) -> Progress:
    """
    Reset user progress to zero.
    
    Args:
        db: Database session
        user_id: User ID
        
    Returns:
        Updated Progress record
    """
    progress = db.query(Progress).filter(Progress.user_id == user_id).first()
    
    if not progress:
        progress = Progress(
            user_id=user_id,
            completed_items=0,
            total_items=0,
            percentage=0.0,
        )
        db.add(progress)
    else:
        progress.completed_items = 0
        progress.percentage = 0.0
    
    progress.last_updated = datetime.utcnow()
    db.commit()
    db.refresh(progress)
    
    return progress
