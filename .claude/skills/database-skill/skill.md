---
name: database-skill
description: Design and manage database tables, migrations, and schemas for scalable and reliable applications.
---

# Database Skill

## Instructions

1. **Schema Design**
   - Design normalized and scalable database schemas
   - Define clear relationships (one-to-one, one-to-many, many-to-many)
   - Use appropriate data types and constraints

2. **Table Creation**
   - Create database tables with primary keys
   - Add foreign keys for relational integrity
   - Apply indexes for performance optimization

3. **Migrations**
   - Create versioned database migrations
   - Support schema updates without data loss
   - Rollback migrations safely when required

4. **Data Integrity**
   - Enforce constraints (NOT NULL, UNIQUE, DEFAULT)
   - Maintain referential integrity
   - Prevent inconsistent or duplicate data

5. **Integration**
   - Work with Backend Agent (e.g., FastAPI)
   - Coordinate with Auth Skill for user-related tables
   - Support ORM tools (e.g., SQLAlchemy, Prisma)

## Best Practices
- Follow database normalization standards
- Use migrations instead of manual schema changes
- Optimize queries with proper indexing
- Keep schema changes backward-compatible
- Document tables and relationships clearly

## Example Structure

sql
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE posts (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  title TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
