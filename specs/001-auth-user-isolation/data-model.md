# Data Model: Todo App Authentication & User Isolation

## Overview
This document describes the data models required for implementing secure authentication and user isolation in the Todo Full-Stack Web Application.

## Entities

### User
Represents a registered user of the system with unique identification, authentication credentials, and personal settings.

**Fields**:
- `id` (string): Unique identifier for the user (UUID format)
- `email` (string): User's email address (unique, validated)
- `name` (string): User's display name
- `created_at` (datetime): Timestamp when the user account was created
- `updated_at` (datetime): Timestamp when the user account was last updated

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Name must be between 1 and 100 characters

### Task
A user-owned item representing a todo item with properties like title, description, due date, and completion status.

**Fields**:
- `id` (string): Unique identifier for the task (UUID format)
- `user_id` (string): Reference to the owning user's ID
- `title` (string): Task title (required)
- `description` (string): Detailed description of the task (optional)
- `completed` (boolean): Whether the task is completed (default: false)
- `due_date` (datetime): Optional deadline for the task
- `created_at` (datetime): Timestamp when the task was created
- `updated_at` (datetime): Timestamp when the task was last updated

**Validation Rules**:
- Title must be between 1 and 200 characters
- User_id must reference an existing user
- Due date cannot be in the past (optional validation)

### JWT Token
A JSON Web Token containing user identity information that is issued upon authentication and used for authorization.

**Fields** (payload):
- `sub` (string): Subject identifier (user ID)
- `email` (string): User's email address
- `exp` (integer): Expiration timestamp (Unix time)
- `iat` (integer): Issued at timestamp (Unix time)
- `jti` (string): JWT ID for token revocation (optional)

**Validation Rules**:
- Token must be signed with the shared secret
- Token must not be expired at time of verification
- Token algorithm must be HS256 (for security)

## Relationships
- One User to Many Tasks (one-to-many relationship)
- Tasks are owned by exactly one User
- Users can only access their own Tasks (enforced by backend)

## State Transitions
- Task.completed can transition from false to true (completion)
- Task.completed can transition from true to false (reopening)
- Task.due_date can be updated until it reaches the due date