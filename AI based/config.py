"""
Application configuration settings.
Provides environment-based configuration for the learning platform.
"""

import os
from datetime import timedelta

# Application Settings
APP_NAME = "AI-Powered Learning Platform"
APP_VERSION = "1.0.0"
DEBUG = os.getenv("DEBUG", "True").lower() == "true"

# JWT Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Database Configuration
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@localhost:5432/learning_platform"
)

# Server Configuration
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", 8000))

# CORS Configuration
ALLOWED_ORIGINS = [
    "http://localhost:3000",  # Frontend development
    "http://localhost:8000",  # Local testing
    "http://127.0.0.1:3000",
]

# Skill Assessment Configuration
SKILL_LEVELS = {
    "Beginner": (0, 40),
    "Intermediate": (40, 70),
    "Advanced": (70, 100),
}

# Predefined Skills for the platform
PREDEFINED_SKILLS = [
    "Python",
    "JavaScript",
    "Data Analysis",
    "Machine Learning",
    "Web Development",
    "Database Design",
    "Cloud Computing",
    "DevOps",
    "API Development",
    "Mobile Development",
]

# Predefined Career Paths
CAREER_PATHS = {
    "Data Scientist": ["Python", "Data Analysis", "Machine Learning"],
    "Full Stack Developer": ["JavaScript", "Python", "Web Development", "Database Design"],
    "Cloud Engineer": ["Cloud Computing", "DevOps", "API Development"],
    "ML Engineer": ["Python", "Machine Learning", "Data Analysis"],
}
