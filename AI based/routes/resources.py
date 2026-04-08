"""
Resource recommendation endpoints.
Provides learning resources (courses, videos, articles) for each skill.
"""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import Resource, Skill
from schemas import ResourceResponse

router = APIRouter(prefix="/api/resources", tags=["Resources"])


@router.get("/skill/{skill_id}", response_model=list[ResourceResponse])
def get_resources_by_skill(skill_id: int, db: Session = Depends(get_db)):
    """
    Get all learning resources for a specific skill.
    
    - **skill_id**: Skill ID

    Returns: List of resources for the skill
    """
    # Validate skill exists
    skill = db.query(Skill).filter(Skill.id == skill_id).first()
    if not skill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    resources = db.query(Resource).filter(
        Resource.skill_id == skill_id
    ).all()
    
    return resources


@router.get("/skill/{skill_id}/level/{level}", response_model=list[ResourceResponse])
def get_resources_by_skill_and_level(
    skill_id: int,
    level: str,
    db: Session = Depends(get_db)
):
    """
    Get learning resources for a skill at a specific level.
    
    - **skill_id**: Skill ID
    - **level**: Skill level (Beginner, Intermediate, Advanced)

    Returns: List of resources for the specified level
    """
    # Validate skill exists
    skill = db.query(Skill).filter(Skill.id == skill_id).first()
    if not skill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )
    
    # Validate level
    valid_levels = ["Beginner", "Intermediate", "Advanced"]
    if level not in valid_levels:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid level. Must be one of: {', '.join(valid_levels)}"
        )
    
    resources = db.query(Resource).filter(
        Resource.skill_id == skill_id,
        Resource.level == level
    ).all()
    
    return resources


@router.get("/resource/{resource_id}", response_model=ResourceResponse)
def get_resource(resource_id: int, db: Session = Depends(get_db)):
    """
    Get a specific resource by ID.
    
    - **resource_id**: Resource ID

    Returns: Resource details
    """
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    
    if not resource:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found"
        )
    
    return resource


@router.get("/type/{resource_type}", response_model=list[ResourceResponse])
def get_resources_by_type(
    resource_type: str,
    db: Session = Depends(get_db)
):
    """
    Get all resources of a specific type.
    
    - **resource_type**: Type of resource (Video, Article, Course, Tutorial)

    Returns: List of resources of the specified type
    """
    valid_types = ["Video", "Article", "Course", "Tutorial"]
    if resource_type not in valid_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid type. Must be one of: {', '.join(valid_types)}"
        )
    
    resources = db.query(Resource).filter(
        Resource.resource_type == resource_type
    ).all()
    
    return resources
