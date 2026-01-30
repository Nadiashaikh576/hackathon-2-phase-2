# API Contracts: Todo Frontend Interface & API Integration

## Overview
This document specifies the API contracts between the frontend and backend for the Todo application. These contracts define the expected request/response formats and behaviors.

## Authentication Endpoints

### POST /auth/signup
Create a new user account

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123",
  "name": "John Doe"
}
```

**Response (200)**:
```json
{
  "success": true,
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2023-01-01T00:00:00Z"
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response (400)**:
```json
{
  "success": false,
  "message": "Validation error",
  "errors": ["Email is already registered"]
}
```

### POST /auth/login
Authenticate a user and return JWT token

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Response (200)**:
```json
{
  "success": true,
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

**Response (401)**:
```json
{
  "success": false,
  "message": "Invalid credentials"
}
```

### POST /auth/logout
Log out the current user

**Request Headers**:
```
Authorization: Bearer {token}
```

**Response (200)**:
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

## Todo Management Endpoints

### GET /users/{user_id}/todos
Retrieve all todos for a specific user

**Request Headers**:
```
Authorization: Bearer {token}
```

**Response (200)**:
```json
[
  {
    "id": 1,
    "user_id": 1,
    "title": "Sample Todo",
    "description": "A sample todo item",
    "completed": false,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
]
```

### POST /users/{user_id}/todos
Create a new todo for a specific user

**Request Headers**:
```
Authorization: Bearer {token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "title": "New Todo",
  "description": "Description of the new todo",
  "completed": false
}
```

**Response (201)**:
```json
{
  "id": 2,
  "user_id": 1,
  "title": "New Todo",
  "description": "Description of the new todo",
  "completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

### GET /users/{user_id}/todos/{id}
Retrieve a specific todo for a specific user

**Request Headers**:
```
Authorization: Bearer {token}
```

**Response (200)**:
```json
{
  "id": 1,
  "user_id": 1,
  "title": "Sample Todo",
  "description": "A sample todo item",
  "completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

### PUT /users/{user_id}/todos/{id}
Update a specific todo for a specific user

**Request Headers**:
```
Authorization: Bearer {token}
Content-Type: application/json
```

**Request Body**:
```json
{
  "title": "Updated Todo",
  "description": "Updated description",
  "completed": true
}
```

**Response (200)**:
```json
{
  "id": 1,
  "user_id": 1,
  "title": "Updated Todo",
  "description": "Updated description",
  "completed": true,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-02T00:00:00Z"
}
```

### DELETE /users/{user_id}/todos/{id}
Delete a specific todo for a specific user

**Request Headers**:
```
Authorization: Bearer {token}
```

**Response (200)**:
```json
{
  "success": true,
  "message": "Todo deleted successfully"
}
```

## Error Responses

### Common Error Formats

**401 Unauthorized**:
```json
{
  "success": false,
  "message": "Unauthorized: Invalid or expired token"
}
```

**403 Forbidden**:
```json
{
  "success": false,
  "message": "Forbidden: Not authorized to access this resource"
}
```

**404 Not Found**:
```json
{
  "success": false,
  "message": "Resource not found"
}
```

**500 Internal Server Error**:
```json
{
  "success": false,
  "message": "Internal server error"
}
```

## Frontend Implementation Requirements

### Authentication Flow
1. Frontend must store JWT tokens securely in localStorage or sessionStorage
2. All authenticated requests must include `Authorization: Bearer {token}` header
3. Frontend must handle token expiration and redirect to login page
4. Frontend must validate user identity based on JWT payload

### Todo Operations
1. Frontend must ensure user_id in URL matches authenticated user's ID
2. Frontend must update UI state optimistically after successful API calls
3. Frontend must handle API errors gracefully with user-friendly messages
4. Frontend must implement proper loading states during API requests