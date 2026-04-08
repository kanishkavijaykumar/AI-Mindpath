# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React/Vue)                     │
│                  (Not included in this repo)                 │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                      FastAPI Server                          │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │  API Routes (REST Endpoints)                            │ │
│  │  ├── Users (Register, Login, Profile)                   │ │
│  │  ├── Quizzes (Get Quiz, Submit Quiz, Results)          │ │
│  │  ├── Skills (List, User Skills, Gap Analysis)          │ │
│  │  ├── Learning Paths (Generate, Get, Update)            │ │
│  │  ├── Resources (By Skill, By Level, By Type)           │ │
│  │  └── Progress (Get, Update, Reset, Summary)            │ │
│  └─────────────────────────────────────────────────────────┘ │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │  Business Logic Services                                │ │
│  │  ├── Authentication & Security (JWT, Password Hash)    │ │
│  │  ├── Skill Assessment (Score Calculation, Levels)      │ │
│  │  ├── Skill Gap Analysis (Compare, Recommend)           │ │
│  │  ├── Learning Path Generation (Rule-based)             │ │
│  │  └── Progress Tracking (Update, Calculate %)           │ │
│  └─────────────────────────────────────────────────────────┘ │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │  Data Access Layer (Pydantic & SQLAlchemy)             │ │
│  │  ├── Schemas (Request/Response Validation)             │ │
│  │  └── Models (ORM Database Models)                      │ │
│  └─────────────────────────────────────────────────────────┘ │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    PostgreSQL Database                       │
│  Tables:                                                     │
│  ├── users                                                   │
│  ├── skills                                                  │
│  ├── user_skills                                             │
│  ├── quizzes                                                 │
│  ├── questions                                               │
│  ├── quiz_results                                            │
│  ├── learning_paths                                          │
│  ├── resources                                               │
│  └── progress                                                │
└─────────────────────────────────────────────────────────────┘
```

---

## Module Organization

### Core Modules

#### `main.py`
- FastAPI application factory
- Route registration
- Middleware configuration
- Startup/shutdown events

#### `config.py`
- Environment configuration
- Application settings
- Skill levels definition
- Career paths mapping

#### `database/`
- **database.py**: Connection setup, session management
- ORM initialization
- Dependency injection for routes

### Data Layer

#### `models/`
- **models.py**: SQLAlchemy ORM models
  - User
  - Skill
  - UserSkill (junction table)
  - Quiz
  - Question
  - QuizResult
  - LearningPath
  - Resource
  - Progress

#### `schemas/`
- **schemas.py**: Pydantic models for validation
  - Request schemas (UserCreate, QuizSubmission, etc.)
  - Response schemas (UserResponse, QuizResultResponse, etc.)
  - Nested schemas for complex objects

### Business Logic

#### `services/`
- **auth.py**: Authentication & password security
  - Password hashing (bcrypt)
  - JWT token generation/verification
  - User authentication
  
- **skill_assessment.py**: Quiz scoring
  - Score calculation
  - Skill level assignment (Beginner/Intermediate/Advanced)
  - User skill storage
  
- **skill_gap.py**: Gap analysis
  - Compare user skills with career goals
  - Identify missing skills
  - Recommend weak skill improvements
  
- **learning_path.py**: Personalized path generation
  - Rule-based path creation
  - Step progression
  - Resource matching
  
- **progress_tracking.py**: Progress management
  - Update completion tracking
  - Percentage calculation
  - Progress statistics

### API Layer

#### `routes/`
- **users.py**: User management (register, login, profile)
- **quizzes.py**: Quiz delivery & scoring
- **skills.py**: Skill management & gap analysis
- **learning_paths.py**: Path generation & progression
- **resources.py**: Resource recommendations
- **progress.py**: Progress tracking & statistics

---

## Data Flow

### User Registration & Onboarding
```
1. User registers → POST /api/users/register
2. Password hashed → bcrypt
3. User created in database
4. Empty progress record initialized
```

### Skill Assessment Workflow
```
1. User takes quiz → GET /api/quizzes/quiz/{skill_id}
2. User submits answers → POST /api/quizzes/submit-quiz
3. Score calculated → (correct / total) × 100
4. Skill level determined → Beginner/Intermediate/Advanced
5. UserSkill record created/updated
6. Quiz result stored
```

### Learning Path Generation
```
1. Skill gap analysis runs → analyze_skill_gap()
2. Missing skills identified
3. Weak skills identified
4. Path steps generated with recommended resources
5. LearningPath record created with JSON steps
6. Progress tracker initialized with total items
```

### Progress Tracking
```
1. User completes learning module
2. Progress updated → increment completed_items
3. Percentage calculated → (completed / total) × 100
4. Last updated timestamp recorded
5. Progress response returned to frontend
```

---

## Key Design Patterns

### 1. Service Layer Pattern
- Separates business logic from routes
- Services handle complex operations
- Easy to test and reuse

### 2. Dependency Injection
- FastAPI's `Depends` for database sessions
- Clean, testable route handlers
- Session management automated

### 3. Schema Validation
- Pydantic validates all inputs
- Type safety with Python typing
- Automatic OpenAPI documentation

### 4. ORM with SQLAlchemy
- Prevents SQL injection
- Type-safe database queries
- Relationship management
- Transaction handling

### 5. JWT Authentication
- Stateless authentication
- Scalable across servers
- Expiring tokens for security

---

## Database Schema

### Users
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    career_goal VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Skills
```sql
CREATE TABLE skills (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) UNIQUE NOT NULL,
    description TEXT
);
```

### UserSkills (Many-to-Many)
```sql
CREATE TABLE user_skills (
    id SERIAL PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    skill_id INTEGER FOREIGN KEY,
    level VARCHAR(50) NOT NULL,
    score FLOAT,
    assessed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Quizzes
```sql
CREATE TABLE quizzes (
    id SERIAL PRIMARY KEY,
    skill_id INTEGER FOREIGN KEY,
    difficulty_level VARCHAR(50),
    title VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Questions
```sql
CREATE TABLE questions (
    id SERIAL PRIMARY KEY,
    quiz_id INTEGER FOREIGN KEY,
    question_text TEXT,
    options TEXT, -- JSON array
    correct_answer VARCHAR(500),
    order INTEGER
);
```

### Other tables follow similar patterns...

---

## API Response Pipeline

```
HTTP Request
    ↓
Route Handler (routes/*.py)
    ↓
Validation (Pydantic Schema)
    ↓
Business Logic (services/*.py)
    ↓
Database Operation (SQLAlchemy ORM)
    ↓
Response Assembly
    ↓
Serialization (Response Schema)
    ↓
HTTP Response (JSON)
```

---

## Error Handling

### HTTP Status Codes Used
- `200 OK` - Successful GET/POST
- `201 Created` - Resource created
- `400 Bad Request` - Invalid input
- `401 Unauthorized` - Auth required
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

### Error Response Format
```json
{
    "detail": "Descriptive error message"
}
```

---

## Security Measures

1. **Password Security**
   - bcrypt hashing (cost factor: 12)
   - Never store plain text passwords
   - Constant-time comparison

2. **Authentication**
   - JWT with HS256 signing
   - Token expiration (30 minutes)
   - Secure secret key

3. **Input Validation**
   - Pydantic type checking
   - Email format validation
   - Length constraints

4. **Database Security**
   - Parameterized queries (SQLAlchemy ORM)
   - SQL injection prevention
   - Connection pooling

5. **CORS Protection**
   - Whitelist allowed origins
   - Credential handling

---

## Scalability Considerations

### Current Implementation
- Suitable for: Up to 10,000 concurrent users
- Single PostgreSQL instance
- In-memory JWT validation

### For Production Scaling
1. **Horizontal Scaling**
   - Docker containerization
   - Load balancer (Nginx, AWS ALB)
   - API instances behind proxy

2. **Database Scaling**
   - Read replicas for queries
   - Connection pooling (PgBouncer)
   - Caching layer (Redis)

3. **Async Operations**
   - Move heavy tasks to background (Celery)
   - Add message queues (RabbitMQ)
   - Async email notifications

4. **Monitoring**
   - APM tools (New Relic, DataDog)
   - Log aggregation (CloudWatch, ELK)
   - Performance metrics

---

## Integration Points

### Future LLM Integration
```python
# In learning_path.py
def generate_learning_path_llm(user_id: int):
    # Can call OpenAI/Claude API
    # Generate personalized content
    # Store in learning_path.steps as JSON
```

### Frontend Integration
```javascript
// React example
const token = localStorage.getItem('access_token');
const response = await fetch(
    'http://localhost:8000/api/skills/gap-analysis/1',
    { headers: { 'Authorization': `Bearer ${token}` } }
);
const data = await response.json();
```

---

## Testing Strategy

### Unit Tests
- Service functions with mock database
- Auth functions (hash, verify)
- Score calculation logic

### Integration Tests
- Full API route testing
- Database operations
- Authentication pipeline

### Load Testing
- Concurrent user simulation
- Database connection limits
- API response times

---

## Deployment Checklist

- [ ] Change SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Update DATABASE_URL
- [ ] Configure ALLOWED_ORIGINS
- [ ] Set up proper logging
- [ ] Enable HTTPS/SSL
- [ ] Setup database backups
- [ ] Monitor error rates
- [ ] Load testing
- [ ] Security audit
