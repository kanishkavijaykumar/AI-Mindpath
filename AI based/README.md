# Setup Instructions for the Learning Platform Backend

## Prerequisites
- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

## Installation Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy the example environment file and update with your settings:
```bash
cp .env.example .env
```

Edit `.env` and update:
- `DATABASE_URL`: Your PostgreSQL connection string
- `SECRET_KEY`: A secure random key for JWT authentication

### 3. Database Setup
Create a PostgreSQL database:
```bash
# Using psql
psql -U postgres
CREATE DATABASE learning_platform;
```

### 4. Run the Application
```bash
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`
API Documentation: `http://localhost:8000/docs`

## Project Structure

```
.
├── main.py                 # FastAPI application entry point
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── models/               # SQLAlchemy database models
│   ├── __init__.py
│   └── models.py        # All database models
├── schemas/             # Pydantic request/response schemas
│   ├── __init__.py
│   └── schemas.py       # All Pydantic models
├── database/            # Database configuration
│   ├── __init__.py
│   └── database.py      # Connection and session management
├── services/            # Business logic
│   ├── __init__.py
│   ├── auth.py             # Authentication and security
│   ├── skill_assessment.py # Skill assessment logic
│   ├── skill_gap.py        # Skill gap analysis
│   ├── learning_path.py    # Learning path generation
│   └── progress_tracking.py # Progress tracking
└── routes/              # API endpoints
    ├── __init__.py
    ├── users.py        # User management endpoints
    ├── quizzes.py      # Quiz endpoints
    ├── skills.py       # Skill management endpoints
    ├── learning_paths.py # Learning path endpoints
    ├── resources.py    # Resource recommendation endpoints
    └── progress.py     # Progress tracking endpoints
```

## API Endpoints Overview

### User Management
- `POST /api/users/register` - Register a new user
- `POST /api/users/login` - Login user
- `GET /api/users/profile/{user_id}` - Get user profile
- `PUT /api/users/profile/{user_id}` - Update user profile

### Skill Assessment
- `GET /api/quizzes/quiz/{skill_id}` - Get quiz for a skill
- `POST /api/quizzes/submit-quiz` - Submit quiz answers
- `GET /api/quizzes/results/{user_id}` - Get quiz results

### Skill Management
- `GET /api/skills/all` - Get all skills
- `GET /api/skills/user/{user_id}` - Get user's skills
- `GET /api/skills/gap-analysis/{user_id}` - Skill gap analysis
- `GET /api/skills/recommendations/{user_id}` - Skill recommendations

### Learning Paths
- `POST /api/learning-paths/generate-path` - Generate learning path
- `GET /api/learning-paths/learning-path/{user_id}` - Get learning path
- `POST /api/learning-paths/complete-step/{learning_path_id}` - Mark step complete

### Resources
- `GET /api/resources/skill/{skill_id}` - Get resources for skill
- `GET /api/resources/skill/{skill_id}/level/{level}` - Get resources by level
- `GET /api/resources/type/{resource_type}` - Get resources by type

### Progress Tracking
- `GET /api/progress/{user_id}` - Get user progress
- `POST /api/progress/update` - Update progress
- `POST /api/progress/reset/{user_id}` - Reset progress
- `GET /api/progress/summary/{user_id}` - Get progress summary

## Key Features

### 1. User Authentication
- JWT-based token authentication
- bcrypt password hashing
- Secure login/logout

### 2. Skill Assessment
- MCQ-based quizzes
- Automatic skill level calculation
- Score tracking

### 3. Skill Gap Analysis
- Compare user skills with career goals
- Identify missing skills
- Recommend weak skill improvements

### 4. Personalized Learning Paths
- Rule-based learning path generation
- Three proficiency levels (Beginner, Intermediate, Advanced)
- Dynamic step progression

### 5. Progress Tracking
- Real-time progress updates
- Percentage-based completion tracking
- Learning statistics

### 6. Resource Recommendations
- Curated resources for each skill
- Level-specific recommendations
- Multiple resource types (Video, Article, Course, Tutorial)

## Database Models

### Users
- id, name, email, password (hashed), career_goal, created_at, updated_at

### Skills
- id, name, description

### UserSkills
- id, user_id, skill_id, level, score, assessed_at

### Quizzes
- id, skill_id, difficulty_level, title, created_at

### Questions
- id, quiz_id, question_text, options (JSON), correct_answer, order

### QuizResults
- id, user_id, quiz_id, score, answers (JSON), completed_at

### LearningPaths
- id, user_id, steps (JSON), current_step, completed, created_at, updated_at

### Resources
- id, skill_id, title, link, level, resource_type, description, created_at

### Progress
- id, user_id, completed_items, total_items, percentage, last_updated

## Skill Level Scoring

- 0-40%: **Beginner** - Foundational knowledge
- 40-70%: **Intermediate** - Practical application skills
- 70-100%: **Advanced** - Expert-level mastery

## Development Workflow

1. **Add New Skill**: Insert into skills table
2. **Create Quiz**: Add quiz and questions for skill
3. **User Registration**: User creates account
4. **Take Quiz**: Assess user's knowledge
5. **Analyze Gaps**: Identify missing skills
6. **Generate Path**: Create personalized roadmap
7. **Track Progress**: Monitor completion

## Deployment Considerations

### Production Setup
1. Change `SECRET_KEY` in `.env`
2. Set `DEBUG=False`
3. Use PostgreSQL with proper credentials
4. Set up proper CORS origins
5. Use environment variables for all secrets
6. Configure database backups

### Security
- All passwords are bcrypt hashed
- JWT tokens expire after 30 minutes
- CORS is configured for allowed origins
- Input validation with Pydantic
- SQL injection prevention with SQLAlchemy ORM

### Scalability
- Modular architecture for easy extension
- Database connection pooling
- Prepared for LLM integration
- RESTful API design
- Organized service layer for business logic

## Future Enhancements

1. **LLM Integration**: Use OpenAI/Claude for dynamic content generation
2. **Advanced Analytics**: Track learning velocity and patterns
3. **Adaptive Learning**: Adjust difficulty based on performance
4. **Real-time Notifications**: Progress alerts and recommendations
5. **Social Learning**: Peer collaboration features
6. **Mobile App**: Native iOS/Android support
7. **Video Processing**: Integrated video learning modules
8. **Advanced Recommendations**: ML-based skill recommendations

## Support and Documentation

For API documentation, visit: `http://localhost:8000/docs`
This provides interactive Swagger UI to test all endpoints.

## License

Copyright © 2024 Learning Platform. All rights reserved.
