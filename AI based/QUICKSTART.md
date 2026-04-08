# Quick Start Guide

## Get Up and Running in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Setup Database
```bash
# Create PostgreSQL database
createdb learning_platform

# Or in PostgreSQL console:
CREATE DATABASE learning_platform;
```

### Step 3: Configure Environment
```bash
cp .env.example .env
# Edit .env with your database credentials
```

### Step 4: Run the Server
```bash
uvicorn main:app --reload
```

### Step 5: Access the API
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## Example API Workflow

### 1. Register a User
```bash
curl -X POST "http://localhost:8000/api/users/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "securepassword123",
    "career_goal": "Data Scientist"
  }'
```

### 2. Login
```bash
curl -X POST "http://localhost:8000/api/users/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "securepassword123"
  }'
```

### 3. Get Quiz for a Skill
```bash
curl -X GET "http://localhost:8000/api/quizzes/quiz/1" \
  -H "Authorization: Bearer <token>"
```

### 4. Submit Quiz
```bash
curl -X POST "http://localhost:8000/api/quizzes/submit-quiz" \
  -H "Content-Type: application/json" \
  -d '{
    "quiz_id": 1,
    "user_id": 1,
    "answers": ["option1", "option2", "option3"]
  }'
```

### 5. Analyze Skill Gaps
```bash
curl -X GET "http://localhost:8000/api/skills/gap-analysis/1" \
  -H "Authorization: Bearer <token>"
```

### 6. Generate Learning Path
```bash
curl -X POST "http://localhost:8000/api/learning-paths/generate-path" \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1}'
```

### 7. Track Progress
```bash
curl -X POST "http://localhost:8000/api/progress/update" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "increment": 1
  }'
```

---

## Key Concepts

### Skill Levels
- **Beginner**: 0-40% - Basic understanding
- **Intermediate**: 40-70% - Practical skills
- **Advanced**: 70-100% - Expert level

### Learning Path Steps
Each step represents a learning module with:
- Skill to learn
- Difficulty level (Beginner/Intermediate/Advanced)
- Recommended resources
- Estimated hours

### Progress Tracking
- Tracks completed items
- Calculates percentage (completed/total × 100)
- Updates in real-time

---

## Database Initialization

The database tables are automatically created when the app starts.
To seed with sample data, you can run SQL scripts:

```sql
-- Insert sample skills
INSERT INTO skills (name, description) VALUES
('Python', 'Programming language for data and web'),
('Data Analysis', 'Statistical analysis and data visualization'),
('Machine Learning', 'Build predictive models'),
('Web Development', 'Full-stack web application development'),
('Database Design', 'Relational and NoSQL databases');

-- Insert sample resources
INSERT INTO resources (skill_id, title, link, level, resource_type)
VALUES
(1, 'Python for Beginners', 'https://example.com/python', 'Beginner', 'Course'),
(2, 'Data Analysis with Pandas', 'https://example.com/pandas', 'Intermediate', 'Tutorial');
```

---

## Troubleshooting

### Database Connection Error
- Check PostgreSQL is running
- Verify DATABASE_URL in .env
- Ensure database exists: `psql -l | grep learning_platform`

### Port Already in Use
```bash
# Change port
uvicorn main:app --port 8001
```

### Import Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### JWT Token Errors
- Generate new token with login endpoint
- Check SECRET_KEY in .env
- Tokens expire after 30 minutes (configurable)

---

## Next Steps

1. **Seed Sample Data**: Create skills, quizzes, and resources
2. **Frontend Integration**: Connect React/Vue frontend
3. **Testing**: Run unit and integration tests
4. **Deployment**: Deploy to production (Heroku, AWS, etc.)
5. **Monitoring**: Add logging and error tracking
6. **LLM Integration**: Connect to OpenAI/Claude APIs
