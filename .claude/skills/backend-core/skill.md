---
name: backend-skill
description: Generate backend routes, handle HTTP requests and responses, and connect applications to databases.
---

# Backend Skill

## Instructions

1. **Route Generation**
   - Create RESTful API routes
   - Follow clean and scalable route structure
   - Support CRUD operations

2. **Request & Response Handling**
   - Parse incoming requests correctly
   - Validate request data
   - Send proper HTTP status codes
   - Return consistent JSON responses

3. **Database Connectivity**
   - Connect backend services to a database
   - Perform create, read, update, and delete operations
   - Handle database errors gracefully

4. **Business Logic**
   - Separate logic from routes
   - Keep controllers clean and reusable
   - Apply middleware where necessary

## Best Practices
- Follow REST API standards
- Use environment variables for configuration
- Implement proper error handling
- Keep code modular and maintainable
- Ensure secure database connections

## Example Structure
```python
from fastapi import FastAPI
from database import get_db

app = FastAPI()

@app.get("/users")
def get_users(db = Depends(get_db)):
    return {"users": db.fetch_all()}

@app.post("/users")
def create_user(user: User, db = Depends(get_db)):
    db.save(user)
    return {"message": "User created successfully"}
