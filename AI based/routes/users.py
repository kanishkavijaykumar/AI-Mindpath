"""
User registration and authentication endpoints.
Handles user creation, login, and profile management.
"""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import User
from schemas import UserCreate, UserLogin, UserResponse, TokenResponse
from services.auth import (
    hash_password,
    authenticate_user,
    create_access_token,
)

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.
    
    - **name**: User's full name
    - **email**: User's email (must be unique)
    - **password**: User's password (min 8 characters)
    - **career_goal**: Optional career goal

    Returns: Created user object
    """
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user with hashed password
    hashed_password = hash_password(user_data.password)
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        password=hashed_password,
        career_goal=user_data.career_goal,
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user


@router.post("/login", response_model=TokenResponse)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    """
    Login user and return JWT token.
    
    - **email**: User's email
    - **password**: User's password

    Returns: JWT access token
    """
    try:
        user = authenticate_user(db, user_data.email, user_data.password)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )
    
    # Create access token
    access_token = create_access_token(user.id, user.email)
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user.id,
        user_email=user.email,
    )


@router.get("/profile/{user_id}", response_model=UserResponse)
def get_user_profile(user_id: int, db: Session = Depends(get_db)):
    """
    Get user profile by user ID.
    
    - **user_id**: User's ID

    Returns: User profile information
    """
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user


@router.put("/profile/{user_id}", response_model=UserResponse)
def update_user_profile(user_id: int, user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Update user profile.
    
    - **user_id**: User's ID
    - **name**: Updated name
    - **email**: Updated email
    - **career_goal**: Updated career goal

    Returns: Updated user object
    """
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Check email uniqueness if changed
    if user_data.email != user.email:
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already in use"
            )
    
    # Update user
    user.name = user_data.name
    user.email = user_data.email
    user.career_goal = user_data.career_goal
    
    db.commit()
    db.refresh(user)
    
    return user
