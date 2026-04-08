"""
Sample seed data script for populating the learning platform database
with initial skills, quizzes, questions, and resources.

Run this after the database is initialized to populate with sample data.
"""

import json
from database.database import SessionLocal
from models.models import (
    Skill, Quiz, Question, Resource, User
)
from services.auth import hash_password

def seed_database():
    """
    Populate database with sample data.
    """
    db = SessionLocal()
    
    try:
        # Clear existing data (optional - only for development)
        # db.query(Skill).delete()
        # db.commit()
        
        # ==================== Skills ====================
        skills_data = [
            {
                "name": "Python",
                "description": "Object-oriented programming language for web, data, and AI applications"
            },
            {
                "name": "Data Analysis",
                "description": "Statistical analysis and data visualization using tools like Pandas, Matplotlib"
            },
            {
                "name": "Machine Learning",
                "description": "Build and train predictive models using scikit-learn, TensorFlow"
            },
            {
                "name": "Web Development",
                "description": "Full-stack web application development with frontend and backend"
            },
            {
                "name": "Database Design",
                "description": "Relational databases (PostgreSQL) and NoSQL databases (MongoDB)"
            },
        ]
        
        skills = []
        for skill_data in skills_data:
            skill = db.query(Skill).filter(Skill.name == skill_data["name"]).first()
            if not skill:
                skill = Skill(**skill_data)
                db.add(skill)
                db.flush()
            skills.append(skill)
        
        db.commit()
        print(f"✅ Created {len(skills)} skills")
        
        # ==================== Quizzes ====================
        quizzes_data = [
            {
                "skill_id": 1,  # Python
                "difficulty_level": "Beginner",
                "title": "Python Basics Quiz"
            },
            {
                "skill_id": 1,  # Python
                "difficulty_level": "Intermediate",
                "title": "Python Advanced Concepts"
            },
            {
                "skill_id": 2,  # Data Analysis
                "difficulty_level": "Beginner",
                "title": "Data Analysis Fundamentals"
            },
            {
                "skill_id": 3,  # Machine Learning
                "difficulty_level": "Beginner",
                "title": "Machine Learning Introduction"
            },
        ]
        
        quizzes = []
        for quiz_data in quizzes_data:
            quiz = db.query(Quiz).filter(
                Quiz.skill_id == quiz_data["skill_id"],
                Quiz.difficulty_level == quiz_data["difficulty_level"]
            ).first()
            if not quiz:
                quiz = Quiz(**quiz_data)
                db.add(quiz)
                db.flush()
            quizzes.append(quiz)
        
        db.commit()
        print(f"✅ Created {len(quizzes)} quizzes")
        
        # ==================== Questions ====================
        questions_data = [
            # Python Beginner Quiz
            {
                "quiz_id": 1,
                "question_text": "What is Python?",
                "options": ["A programming language", "A snake type", "A music genre", "A type of food"],
                "correct_answer": "A programming language",
                "order": 1
            },
            {
                "quiz_id": 1,
                "question_text": "What symbol is used for comments in Python?",
                "options": ["//", "/*", "#", "--"],
                "correct_answer": "#",
                "order": 2
            },
            {
                "quiz_id": 1,
                "question_text": "Which keyword is used to define a function in Python?",
                "options": ["function", "def", "func", "define"],
                "correct_answer": "def",
                "order": 3
            },
            # Python Intermediate Quiz
            {
                "quiz_id": 2,
                "question_text": "What is a decorator in Python?",
                "options": [
                    "A function that modifies another function",
                    "A class decorator",
                    "A Python syntax element",
                    "A type of variable"
                ],
                "correct_answer": "A function that modifies another function",
                "order": 1
            },
            {
                "quiz_id": 2,
                "question_text": "What is the purpose of *args?",
                "options": [
                    "To pass keyword arguments",
                    "To pass variable length argument list",
                    "To pass single argument",
                    "None of the above"
                ],
                "correct_answer": "To pass variable length argument list",
                "order": 2
            },
            # Data Analysis Beginner
            {
                "quiz_id": 3,
                "question_text": "What is Pandas used for?",
                "options": [
                    "Data manipulation and analysis",
                    "Web development",
                    "Game development",
                    "System administration"
                ],
                "correct_answer": "Data manipulation and analysis",
                "order": 1
            },
            # Machine Learning Beginner
            {
                "quiz_id": 4,
                "question_text": "What is supervised learning?",
                "options": [
                    "Learning without labels",
                    "Learning with labeled data",
                    "Learning from experiments",
                    "A type of neural network"
                ],
                "correct_answer": "Learning with labeled data",
                "order": 1
            },
        ]
        
        question_count = 0
        for q_data in questions_data:
            quiz_id = q_data["quiz_id"]
            order = q_data["order"]
            existing = db.query(Question).filter(
                Question.quiz_id == quiz_id,
                Question.order == order
            ).first()
            if not existing:
                question = Question(
                    quiz_id=q_data["quiz_id"],
                    question_text=q_data["question_text"],
                    options=json.dumps(q_data["options"]),
                    correct_answer=q_data["correct_answer"],
                    order=q_data["order"]
                )
                db.add(question)
                question_count += 1
        
        db.commit()
        print(f"✅ Created {question_count} questions")
        
        # ==================== Resources ====================
        resources_data = [
            # Python Resources
            {
                "skill_id": 1,
                "title": "Python for Beginners - Microsoft Learn",
                "link": "https://learn.microsoft.com/en-us/training/modules/intro-to-python/",
                "level": "Beginner",
                "resource_type": "Course",
                "description": "Interactive course to learn Python basics"
            },
            {
                "skill_id": 1,
                "title": "Advanced Python Concepts",
                "link": "https://youtube.com/watch?v=python_advanced",
                "level": "Intermediate",
                "resource_type": "Video",
                "description": "Deep dive into decorators, generators, and async"
            },
            {
                "skill_id": 1,
                "title": "Python Design Patterns",
                "link": "https://refactoring.guru/design-patterns/python",
                "level": "Advanced",
                "resource_type": "Article",
                "description": "Learn common design patterns in Python"
            },
            # Data Analysis Resources
            {
                "skill_id": 2,
                "title": "Pandas Basics Tutorial",
                "link": "https://pandas.pydata.org/getting_started.html",
                "level": "Beginner",
                "resource_type": "Tutorial",
                "description": "Official Pandas getting started guide"
            },
            {
                "skill_id": 2,
                "title": "Data Visualization with Matplotlib",
                "link": "https://matplotlib.org/stable/tutorials/index.html",
                "level": "Intermediate",
                "resource_type": "Course",
                "description": "Create compelling data visualizations"
            },
            # Machine Learning Resources
            {
                "skill_id": 3,
                "title": "ML Basics - Andrew Ng Course",
                "link": "https://www.coursera.org/learn/machine-learning",
                "level": "Beginner",
                "resource_type": "Course",
                "description": "Industry-leading machine learning course"
            },
            {
                "skill_id": 3,
                "title": "scikit-learn Documentation",
                "link": "https://scikit-learn.org/stable/",
                "level": "Intermediate",
                "resource_type": "Article",
                "description": "Complete scikit-learn library documentation"
            },
            # Web Development Resources
            {
                "skill_id": 4,
                "title": "FastAPI Tutorial",
                "link": "https://fastapi.tiangolo.com/tutorial/",
                "level": "Intermediate",
                "resource_type": "Tutorial",
                "description": "Learn to build modern web APIs with FastAPI"
            },
        ]
        
        resource_count = 0
        for r_data in resources_data:
            existing = db.query(Resource).filter(
                Resource.skill_id == r_data["skill_id"],
                Resource.title == r_data["title"]
            ).first()
            if not existing:
                resource = Resource(**r_data)
                db.add(resource)
                resource_count += 1
        
        db.commit()
        print(f"✅ Created {resource_count} resources")
        
        # ==================== Sample Users ====================
        sample_users = [
            {
                "name": "Alice Johnson",
                "email": "alice@example.com",
                "password": hash_password("password123"),
                "career_goal": "Data Scientist"
            },
            {
                "name": "Bob Smith",
                "email": "bob@example.com",
                "password": hash_password("password123"),
                "career_goal": "Full Stack Developer"
            },
        ]
        
        user_count = 0
        for user_data in sample_users:
            existing = db.query(User).filter(
                User.email == user_data["email"]
            ).first()
            if not existing:
                user = User(**user_data)
                db.add(user)
                user_count += 1
        
        db.commit()
        print(f"✅ Created {user_count} sample users")
        
        print("\n✨ Database seeded successfully!")
        print("Sample users created:")
        print("  - alice@example.com / password123 (Data Scientist)")
        print("  - bob@example.com / password123 (Full Stack Developer)")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("🌱 Seeding learning platform database...\n")
    seed_database()
