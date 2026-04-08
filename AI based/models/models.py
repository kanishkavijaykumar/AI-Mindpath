"""
SQLAlchemy database models for the learning platform.
Includes User, Skill, Quiz, Question, Learning Path, and Progress tracking.
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


class User(Base):
    """
    User model: stores user account information and career goals.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)  # Will be hashed
    career_goal = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user_skills = relationship("UserSkill", back_populates="user", cascade="all, delete-orphan")
    quiz_results = relationship("QuizResult", back_populates="user", cascade="all, delete-orphan")
    learning_paths = relationship("LearningPath", back_populates="user", cascade="all, delete-orphan")
    progress = relationship("Progress", back_populates="user", uselist=False, cascade="all, delete-orphan")


class Skill(Base):
    """
    Skill model: represents skills like Python, Data Analysis, etc.
    """
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)

    # Relationships
    user_skills = relationship("UserSkill", back_populates="skill", cascade="all, delete-orphan")
    quizzes = relationship("Quiz", back_populates="skill", cascade="all, delete-orphan")
    resources = relationship("Resource", back_populates="skill", cascade="all, delete-orphan")


class UserSkill(Base):
    """
    UserSkill model: junction table tracking user's skill level and score.
    """
    __tablename__ = "user_skills"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)
    level = Column(String(50), nullable=False)  # Beginner, Intermediate, Advanced
    score = Column(Float, nullable=False, default=0.0)  # Latest quiz score
    assessed_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="user_skills")
    skill = relationship("Skill", back_populates="user_skills")


class Quiz(Base):
    """
    Quiz model: represents a quiz for a specific skill and difficulty level.
    """
    __tablename__ = "quizzes"

    id = Column(Integer, primary_key=True, index=True)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)
    difficulty_level = Column(String(50), nullable=False)  # Beginner, Intermediate, Advanced
    title = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    skill = relationship("Skill", back_populates="quizzes")
    questions = relationship("Question", back_populates="quiz", cascade="all, delete-orphan")
    results = relationship("QuizResult", back_populates="quiz", cascade="all, delete-orphan")


class Question(Base):
    """
    Question model: MCQ questions within a quiz.
    """
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    question_text = Column(Text, nullable=False)
    options = Column(Text, nullable=False)  # JSON string: ["option1", "option2", "option3", "option4"]
    correct_answer = Column(String(500), nullable=False)  # The correct option
    order = Column(Integer, nullable=False)  # Question order in quiz

    # Relationships
    quiz = relationship("Quiz", back_populates="questions")


class QuizResult(Base):
    """
    QuizResult model: tracks user's quiz performance.
    """
    __tablename__ = "quiz_results"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    quiz_id = Column(Integer, ForeignKey("quizzes.id"), nullable=False)
    score = Column(Float, nullable=False)  # Score out of 100
    answers = Column(Text, nullable=True)  # JSON string of user's answers
    completed_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="quiz_results")
    quiz = relationship("Quiz", back_populates="results")


class LearningPath(Base):
    """
    LearningPath model: personalized learning roadmap for each user.
    """
    __tablename__ = "learning_paths"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    steps = Column(Text, nullable=False)  # JSON string representing the learning path steps
    current_step = Column(Integer, nullable=False, default=0)  # Current step index
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="learning_paths")


class Resource(Base):
    """
    Resource model: learning materials (courses, videos, articles) for each skill.
    """
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)
    title = Column(String(255), nullable=False)
    link = Column(String(500), nullable=False)
    level = Column(String(50), nullable=False)  # Beginner, Intermediate, Advanced
    resource_type = Column(String(50), nullable=False)  # Video, Article, Course, Tutorial
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    skill = relationship("Skill", back_populates="resources")


class Progress(Base):
    """
    Progress model: tracks user's overall learning progress.
    """
    __tablename__ = "progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)
    completed_items = Column(Integer, nullable=False, default=0)
    total_items = Column(Integer, nullable=False, default=0)
    percentage = Column(Float, nullable=False, default=0.0)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="progress")
