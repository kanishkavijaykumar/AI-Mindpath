"""
Skill assessment and quiz endpoints.
Handles quiz delivery and score calculation.
"""

import json
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from models.models import Quiz, Question, QuizResult, User
from schemas import QuizResponse, QuizSubmission, QuizResultResponse
from services.skill_assessment import (
    calculate_quiz_score,
    assess_user_skills,
)

router = APIRouter(prefix="/api/quizzes", tags=["Quizzes"])


@router.get("/quiz/{skill_id}", response_model=QuizResponse)
def get_quiz_by_skill(skill_id: int, db: Session = Depends(get_db)):
    """
    Fetch a quiz for a specific skill.
    
    - **skill_id**: Skill ID to get quiz for

    Returns: Quiz with all questions
    """
    # Get a quiz for this skill (Beginner level)
    quiz = db.query(Quiz).filter(
        Quiz.skill_id == skill_id,
        Quiz.difficulty_level == "Beginner"
    ).first()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found for this skill"
        )
    
    return quiz


@router.post("/submit-quiz", response_model=QuizResultResponse)
def submit_quiz(submission: QuizSubmission, db: Session = Depends(get_db)):
    """
    Submit quiz answers and calculate score.
    
    - **quiz_id**: Quiz ID
    - **user_id**: User ID submitting the quiz
    - **answers**: List of user's answers

    Returns: Quiz result with calculated score and skill level
    """
    # Validate quiz exists
    quiz = db.query(Quiz).filter(Quiz.id == submission.quiz_id).first()
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found"
        )
    
    # Validate user exists
    user = db.query(User).filter(User.id == submission.user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Get all questions for this quiz
    questions = db.query(Question).filter(
        Question.quiz_id == submission.quiz_id
    ).order_by(Question.order).all()
    
    if not questions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Quiz has no questions"
        )
    
    # Validate answer count
    if len(submission.answers) != len(questions):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Expected {len(questions)} answers, got {len(submission.answers)}"
        )
    
    # Calculate correct answers
    correct_count = 0
    for i, question in enumerate(questions):
        if submission.answers[i] == question.correct_answer:
            correct_count += 1
    
    # Calculate score
    score = calculate_quiz_score(len(questions), correct_count)
    
    # Create quiz result
    quiz_result = QuizResult(
        user_id=submission.user_id,
        quiz_id=submission.quiz_id,
        score=score,
        answers=json.dumps(submission.answers),
    )
    
    db.add(quiz_result)
    db.commit()
    db.refresh(quiz_result)
    
    # Assess user skills based on score
    assess_user_skills(db, submission.user_id, submission.quiz_id, score)
    
    return quiz_result


@router.get("/results/{user_id}")
def get_user_quiz_results(user_id: int, db: Session = Depends(get_db)):
    """
    Get all quiz results for a user.
    
    - **user_id**: User ID

    Returns: List of quiz results
    """
    # Validate user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    results = db.query(QuizResult).filter(
        QuizResult.user_id == user_id
    ).all()
    
    return results
