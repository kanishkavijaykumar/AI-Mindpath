# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
All protected endpoints require JWT token in the Authorization header:
```
Authorization: Bearer <token>
```

---

## Endpoints Reference

### 🔐 User Management

#### Register User
```
POST /api/users/register
```
**Request:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123",
  "career_goal": "Data Scientist"
}
```
**Response (201 Created):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "career_goal": "Data Scientist",
  "created_at": "2024-01-01T00:00:00"
}
```

#### Login
```
POST /api/users/login
```
**Request:**
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```
**Response (200 OK):**
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer",
  "user_id": 1,
  "user_email": "john@example.com"
}
```

#### Get Profile
```
GET /api/users/profile/{user_id}
```
**Response:**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "career_goal": "Data Scientist",
  "created_at": "2024-01-01T00:00:00"
}
```

---

### 📝 Quizzes

#### Get Quiz
```
GET /api/quizzes/quiz/{skill_id}
```
**Response:**
```json
{
  "id": 1,
  "skill_id": 1,
  "difficulty_level": "Beginner",
  "title": "Python Basics",
  "questions": [
    {
      "id": 1,
      "quiz_id": 1,
      "question_text": "What is Python?",
      "options": "[\"A programming language\", \"A snake\", \"Both\", \"Neither\"]",
      "correct_answer": "A programming language",
      "order": 1
    }
  ]
}
```

#### Submit Quiz
```
POST /api/quizzes/submit-quiz
```
**Request:**
```json
{
  "quiz_id": 1,
  "user_id": 1,
  "answers": ["A programming language", "Print statement", "3.8"]
}
```
**Response:**
```json
{
  "id": 1,
  "user_id": 1,
  "quiz_id": 1,
  "score": 85.0,
  "completed_at": "2024-01-01T00:00:00"
}
```

#### Get Quiz Results
```
GET /api/quizzes/results/{user_id}
```
**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "quiz_id": 1,
    "score": 85.0,
    "completed_at": "2024-01-01T00:00:00"
  }
]
```

---

### 🎯 Skills

#### Get All Skills
```
GET /api/skills/all
```
**Response:**
```json
[
  {
    "id": 1,
    "name": "Python",
    "description": "Programming language"
  },
  {
    "id": 2,
    "name": "Data Analysis",
    "description": "Statistical analysis"
  }
]
```

#### Get User Skills
```
GET /api/skills/user/{user_id}
```
**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "skill_id": 1,
    "level": "Intermediate",
    "score": 65.0,
    "assessed_at": "2024-01-01T00:00:00"
  }
]
```

#### Skill Gap Analysis
```
GET /api/skills/gap-analysis/{user_id}
```
**Response:**
```json
{
  "user_id": 1,
  "career_goal": "Data Scientist",
  "current_skills": [
    {
      "skill_id": 1,
      "skill_name": "Python",
      "level": "Intermediate",
      "score": 65.0
    }
  ],
  "missing_skills": [
    {
      "skill_id": 2,
      "skill_name": "Data Analysis"
    }
  ],
  "weak_skills": [],
  "total_skills_needed": 3,
  "skills_acquired": 1,
  "progress_percentage": 33.33
}
```

#### Get Recommendations
```
GET /api/skills/recommendations/{user_id}
```
**Response:**
```json
{
  "user_id": 1,
  "recommended_skills": [
    {
      "skill_id": 2,
      "skill_name": "Data Analysis",
      "description": "Statistical analysis"
    }
  ],
  "count": 1
}
```

---

### 🗺️ Learning Paths

#### Generate Learning Path
```
POST /api/learning-paths/generate-path
```
**Request:**
```json
{
  "user_id": 1
}
```
**Response:**
```json
{
  "id": 1,
  "user_id": 1,
  "steps": [
    {
      "skill_id": 2,
      "skill_name": "Data Analysis",
      "level": "Beginner",
      "resource_id": 1,
      "estimated_hours": 10.0,
      "completed": false
    }
  ],
  "current_step": 0,
  "completed": false,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

#### Get Learning Path
```
GET /api/learning-paths/learning-path/{user_id}
```
**Response:** (Same as above)

#### Complete Step
```
POST /api/learning-paths/complete-step/{learning_path_id}
```
**Response:** Learning path with updated current_step

#### Get Progress
```
GET /api/learning-paths/progress/{user_id}
```
**Response:**
```json
{
  "user_id": 1,
  "learning_path_id": 1,
  "total_steps": 5,
  "completed_steps": 2,
  "current_step": 2,
  "path_completed": false,
  "progress_percentage": 40.0
}
```

---

### 📚 Resources

#### Get Resources by Skill
```
GET /api/resources/skill/{skill_id}
```
**Response:**
```json
[
  {
    "id": 1,
    "skill_id": 2,
    "title": "Data Analysis with Pandas",
    "link": "https://example.com/pandas",
    "level": "Beginner",
    "resource_type": "Course",
    "description": "Learn data analysis basics"
  }
]
```

#### Get Resources by Level
```
GET /api/resources/skill/{skill_id}/level/{level}
```
**Parameters:**
- `level`: "Beginner", "Intermediate", or "Advanced"

#### Get Resources by Type
```
GET /api/resources/type/{resource_type}
```
**Parameters:**
- `resource_type`: "Video", "Article", "Course", or "Tutorial"

---

### 📈 Progress

#### Get User Progress
```
GET /api/progress/{user_id}
```
**Response:**
```json
{
  "id": 1,
  "user_id": 1,
  "completed_items": 3,
  "total_items": 10,
  "percentage": 30.0,
  "last_updated": "2024-01-01T00:00:00"
}
```

#### Update Progress
```
POST /api/progress/update
```
**Request:**
```json
{
  "user_id": 1,
  "increment": 1
}
```
**Response:** Updated progress with new percentage

#### Reset Progress
```
POST /api/progress/reset/{user_id}
```
**Response:** Progress reset to zero

#### Get Progress Summary
```
GET /api/progress/summary/{user_id}
```
**Response:**
```json
{
  "user_id": 1,
  "user_name": "John Doe",
  "user_email": "john@example.com",
  "completed_items": 3,
  "total_items": 10,
  "percentage": 30.0,
  "status": "In Progress",
  "items_remaining": 7,
  "last_updated": "2024-01-01T00:00:00"
}
```

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Auth required |
| 404 | Not Found - Resource not found |
| 500 | Server Error - Internal error |

---

## Error Response Format

```json
{
  "detail": "Error message describing what went wrong"
}
```

---

## Rate Limiting

Currently no rate limiting. Consider adding for production.

---

## Pagination

Not currently implemented. Can be added for endpoints returning lists.

---

## JSONAPI Compliance

Responses follow standard REST conventions but not strict JSONAPI format.

---

## WebSocket Support

Not currently implemented. Can be added for real-time progress updates.

---

## Testing

Use Swagger UI at `/docs` to test endpoints interactively.

```python
# Python example
import requests

response = requests.post(
    'http://localhost:8000/api/users/login',
    json={
        'email': 'john@example.com',
        'password': 'password123'
    }
)
token = response.json()['access_token']

# Use token for protected endpoints
headers = {'Authorization': f'Bearer {token}'}
results = requests.get(
    'http://localhost:8000/api/quizzes/results/1',
    headers=headers
)
```
