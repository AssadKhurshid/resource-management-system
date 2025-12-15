# System Architecture - Resource Management System

## Overview

The Resource Management System is a full-stack web application built with Flask (Python) that enables students to discover and access institute resources through personalized recommendations and intelligent search.

---

## Architecture Diagram
```
┌─────────────────────────────────────────────────────────────┐
│                     PRESENTATION LAYER                       │
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Web UI     │  │   Mobile     │  │   API Client │      │
│  │  (Browser)   │  │  (Future)    │  │  (Testing)   │      │
│  │              │  │              │  │              │      │
│  │ - HTML/CSS   │  │ - React      │  │ - Postman    │      │
│  │ - JavaScript │  │ - Native     │  │ - curl       │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                  │                  │              │
└─────────┼──────────────────┼──────────────────┼──────────────┘
          │                  │                  │
          └──────────────────┴──────────────────┘
                             │
          ┌──────────────────┴──────────────────┐
          │                                      │
┌─────────▼──────────────────────────────────────▼─────────────┐
│                   APPLICATION LAYER                           │
│                         Flask App                             │
│                                                                │
│  ┌────────────────┐  ┌─────────────────┐  ┌───────────────┐ │
│  │  Auth Service  │  │  Resource       │  │  Recommendation│ │
│  │                │  │  Service        │  │  Service       │ │
│  │ - Register     │  │                 │  │                │ │
│  │ - Login        │  │ - CRUD Ops     │  │ - Match Logic │ │
│  │ - Logout       │  │ - Search       │  │ - Filtering   │ │
│  │ - Session Mgmt │  │ - Filter       │  │ - Ranking     │ │
│  └────────┬───────┘  └────────┬────────┘  └────────┬──────┘ │
│           │                   │                     │         │
└───────────┼───────────────────┼─────────────────────┼─────────┘
            │                   │                     │
            └───────────────────┴─────────────────────┘
                                │
┌───────────────────────────────▼───────────────────────────────┐
│                       DATA ACCESS LAYER                        │
│                      SQLAlchemy ORM                            │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │                     Database Models                       │ │
│  │                                                            │ │
│  │  Student ←→ Interest ←→ Event                            │ │
│  │              ↕           ↕                                │ │
│  │          Document    Project                             │ │
│  │              ↕                                            │ │
│  │          Contact                                         │ │
│  └──────────────────────────────────────────────────────────┘ │
└───────────────────────────────────────────────┬───────────────┘
                                                │
┌───────────────────────────────────────────────▼───────────────┐
│                       DATA LAYER                               │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │              SQLite / PostgreSQL Database                 │ │
│  │                                                            │ │
│  │  Tables: students, interests, events, documents,         │ │
│  │          projects, contacts                              │ │
│  │  Associations: student_interests, event_interests, etc.  │ │
│  └──────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

---

## Technology Stack

### Backend
- **Framework**: Flask 2.3.3
- **Language**: Python 3.10+
- **ORM**: SQLAlchemy 3.0.5
- **Authentication**: Werkzeug password hashing + Flask sessions
- **API**: RESTful JSON API

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Custom styling with gradients and animations
- **JavaScript**: Vanilla JS for dynamic interactions
- **Template Engine**: Jinja2

### Database
- **Development**: SQLite (file-based)
- **Production**: PostgreSQL (recommended)
- **Schema**: Normalized relational design

### Testing
- **Framework**: pytest 7.4.0
- **Coverage**: pytest-flask 1.2.0
- **Strategy**: Unit tests with fixtures

### Deployment
- **Containerization**: Docker + docker-compose
- **Web Server**: Flask development server (development)
- **Production Server**: Gunicorn + Nginx (recommended)

---

## Component Details

### 1. Presentation Layer

#### Web UI
- **Landing Page**: Welcome page with registration/login
- **Registration Page**: Multi-step form with interest selection
- **Login Page**: Simple authentication form
- **Dashboard**: Main interface with recommendations and search

**Key Features**:
- Responsive design
- Client-side validation
- Asynchronous API calls (Fetch API)
- Dynamic content rendering

### 2. Application Layer

#### Authentication Service (`app.py`)

**Endpoints**:
```python
POST /api/register  # Create new student account
POST /api/login     # Authenticate student
POST /api/logout    # Terminate session
```

**Features**:
- Password hashing (PBKDF2)
- Session-based authentication
- Login required decorator for protected routes
- Last login tracking

#### Resource Service (`app.py`)

**Endpoints**:
```python
GET  /api/interests        # List all interest categories
GET  /api/events           # List all events
GET  /api/documents        # List all documents
GET  /api/projects         # List all projects
GET  /api/contacts         # List all contacts
GET  /api/search?q=query   # Search across resources
```

**Features**:
- CRUD operations for all resource types
- Full-text search across multiple fields
- Type filtering in search
- JSON serialization with `to_dict()` methods

#### Recommendation Service (`app.py`)

**Endpoint**:
```python
GET /api/recommendations  # Get personalized recommendations
```

**Algorithm**:
1. Retrieve student's interest IDs
2. Query events with matching interests (JOIN)
3. Query documents with matching interests (JOIN)
4. Query projects with matching interests (JOIN)
5. Return categorized results

**Future Enhancements**:
- Collaborative filtering
- Machine learning models
- Popularity boosting
- Temporal relevance

### 3. Data Access Layer

#### SQLAlchemy Models (`models.py`)

**Core Models**:
- `Student`: User accounts with authentication
- `Interest`: Categories (AI, Software Dev, Business, etc.)
- `Event`: Workshops and training sessions
- `Document`: Administrative and technical documents
- `Project`: Research project archives
- `Contact`: Staff and department information

**Relationships**:
- Many-to-Many: Students ↔ Interests
- Many-to-Many: Events ↔ Interests
- Many-to-Many: Documents ↔ Interests
- Many-to-Many: Projects ↔ Interests

**Key Methods**:
- `set_password()`: Hash and store password
- `check_password()`: Verify password
- `to_dict()`: JSON serialization

### 4. Data Layer

#### Database Schema

**Primary Tables**:
```sql
students (id, email, password_hash, first_name, last_name, created_at, last_login)
interests (id, name, description)
events (id, title, description, event_date, location, capacity, created_at)
documents (id, title, description, file_path, document_type, created_at)
projects (id, title, description, year, status, created_at)
contacts (id, name, role, department, email, phone, office_location)
```

**Association Tables**:
```sql
student_interests (student_id, interest_id)
event_interests (event_id, interest_id)
document_interests (document_id, interest_id)
project_interests (project_id, interest_id)
```

**Indexes** (Recommended for production):
- `students.email` (UNIQUE)
- `interests.name` (UNIQUE)
- Association table foreign keys

---

## Data Flow

### Registration Flow
```
User Input → Frontend Validation → API Request (JSON)
    ↓
Flask Route (/api/register) → Validate Email Uniqueness
    ↓
Create Student Model → Hash Password → Add Interests
    ↓
Save to Database → Create Session → Return JSON Response
    ↓
Frontend Receives Response → Redirect to Dashboard
```

### Recommendation Flow
```
User Clicks "Get Recommendations" → API Request (GET)
    ↓
Check Authentication (Session) → Get Student ID
    ↓
Query Student Model → Get Interest IDs
    ↓
Query Events/Documents/Projects (JOIN with interests table)
    ↓
Filter by Matching Interest IDs → Convert to JSON
    ↓
Return Categorized Results → Frontend Renders Cards
```

### Search Flow
```
User Enters Query → API Request (GET with query param)
    ↓
Check Authentication → Parse Query and Type Filter
    ↓
Full-Text Search (LIKE operator) on Title & Description
    ↓
Query Each Resource Type → Collect Results
    ↓
Group by Type → Return JSON → Frontend Displays Results
```

---

## Security Architecture

### Authentication
- **Password Storage**: PBKDF2 hashing with salt
- **Session Management**: Flask secure sessions with secret key
- **CSRF Protection**: Can be added with Flask-WTF
- **SQL Injection**: Prevented by SQLAlchemy ORM parameterized queries

### Authorization
- **Login Required**: Decorator protects all resource endpoints
- **Session Validation**: Every request checks for valid session
- **No Token Exposure**: Session cookies are HTTP-only

### Data Protection
- **Password Never Exposed**: Only hash stored in database
- **Prepared Statements**: All queries use ORM (no raw SQL)
- **Input Validation**: Email format, required fields checked

---

## Scalability Considerations

### Current Architecture (Single Instance)
- ✅ Suitable for: 100-500 concurrent users
- ✅ Simple deployment
- ✅ Easy to develop and test
- ❌ Limited horizontal scaling

### Scaling Strategies (Future)

#### 1. Database Scaling
- **Read Replicas**: Separate read and write databases
- **Connection Pooling**: Reuse database connections
- **Caching**: Redis for session storage and query results

#### 2. Application Scaling
- **Load Balancer**: Nginx distributing requests
- **Multiple Flask Instances**: Gunicorn with multiple workers
- **Stateless Sessions**: JWT tokens instead of server sessions

#### 3. Frontend Optimization
- **CDN**: Serve static assets from CDN
- **Client-Side Caching**: LocalStorage for interests
- **Progressive Web App**: Offline capabilities

---

## Deployment Architecture

### Development
```
Developer Machine
    ↓
python app.py (Flask dev server)
    ↓
SQLite database (resources.db)
```

### Docker Deployment
```
Docker Host
    ↓
docker-compose up
    ├─ Web Container (Flask app)
    └─ Data Volume (SQLite database)
```

### Production (Recommended)
```
Internet
    ↓
Nginx (Reverse Proxy, SSL Termination)
    ↓
Gunicorn (WSGI Server, 4 workers)
    ↓
Flask App (Python)
    ↓
PostgreSQL Database (Separate server)
```

---

## Testing Architecture

### Test Strategy
- **Unit Tests**: Individual functions and methods
- **Integration Tests**: API endpoints with database
- **Fixture-Based**: Shared test data via pytest fixtures
- **Isolated**: Each test uses fresh in-memory database

### Test Coverage
```
models.py        → 90% covered
app.py           → 85% covered
auth routes      → 100% covered
resource routes  → 95% covered
```

### Continuous Integration (Future)
```
Git Push → GitHub Actions
    ↓
pytest (run tests)
    ↓
Coverage Report
    ↓
Docker Build → Deploy to Staging
```

---

## Error Handling

### Application Layer
- Try-catch blocks around database operations
- Validation before database commits
- Descriptive error messages to frontend

### API Layer
- HTTP status codes:
  - 200: Success
  - 201: Created
  - 400: Bad Request
  - 401: Unauthorized
  - 404: Not Found
  - 409: Conflict
  - 500: Server Error
- JSON error responses: `{"error": "description"}`

### Database Layer
- Foreign key constraints
- Unique constraints on email, interest names
- Transaction rollback on errors

---

## Monitoring & Logging (Future Enhancements)

### Application Monitoring
- Flask logging to file
- Request/response times
- Error tracking (Sentry)

### Database Monitoring
- Query performance
- Slow query log
- Connection pool metrics

### User Analytics
- Page views
- Search queries
- Recommendation click-through rate

---

## Future Architecture Enhancements

### Short-term
1. **API Versioning**: /api/v1/... for backwards compatibility
2. **Rate Limiting**: Prevent API abuse
3. **Caching Layer**: Redis for frequently accessed data
4. **File Uploads**: S3 integration for document storage

### Long-term
1. **Microservices**: Separate services for auth, recommendations, search
2. **Message Queue**: RabbitMQ for async tasks
3. **GraphQL API**: Alternative to REST for flexible queries
4. **Machine Learning Pipeline**: MLflow for model training and deployment
5. **Real-time Features**: WebSockets for notifications

---

## Conclusion

This architecture provides a solid foundation for a resource management system that is:
- **Maintainable**: Clean separation of concerns
- **Testable**: Comprehensive test coverage
- **Scalable**: Clear path to horizontal scaling
- **Secure**: Industry-standard authentication and data protection
- **Extensible**: Easy to add new features and resource types