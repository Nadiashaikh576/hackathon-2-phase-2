# Data Model: Todo Backend API & Database

## Overview
This document describes the data models required for implementing the Todo API backend with user isolation and secure data access.

## Entities

### User
Represents an authenticated user of the system with unique identification and account information.

**Fields**:
- `id` (Integer): Unique identifier for the user (primary key, auto-increment)
- `email` (String): User's email address (unique, indexed, validated)
- `name` (String): User's display name
- `created_at` (DateTime): Timestamp when the user account was created
- `updated_at` (DateTime): Timestamp when the user account was last updated

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Name must be between 1 and 100 characters

### Todo
A user-owned item representing a todo item with properties like title, description, and completion status.

**Fields**:
- `id` (Integer): Unique identifier for the todo (primary key, auto-increment)
- `user_id` (Integer): Reference to the owning user's ID (foreign key, indexed)
- `title` (String): Todo title (required, max 200 characters)
- `description` (String): Detailed description of the todo (optional, max 1000 characters)
- `completed` (Boolean): Whether the todo is completed (default: false)
- `created_at` (DateTime): Timestamp when the todo was created
- `updated_at` (DateTime): Timestamp when the todo was last updated

**Validation Rules**:
- Title must be between 1 and 200 characters
- User_id must reference an existing user
- Title must not be empty or only whitespace

## Relationships
- One User to Many Todos (one-to-many relationship)
- Todos are owned by exactly one User
- Users can only access their own Todos (enforced by backend)

## State Transitions
- Todo.completed can transition from false to true (completing a task)
- Todo.completed can transition from true to false (reopening a task)
- Todo.updated_at is automatically updated on any modification