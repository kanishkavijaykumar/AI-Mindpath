"""
Routes package for API endpoints.
"""
from routes.users import router as users_router
from routes.quizzes import router as quizzes_router
from routes.learning_paths import router as learning_paths_router
from routes.resources import router as resources_router
from routes.progress import router as progress_router
from routes.skills import router as skills_router

__all__ = [
    "users_router",
    "quizzes_router",
    "learning_paths_router",
    "resources_router",
    "progress_router",
    "skills_router",
]
