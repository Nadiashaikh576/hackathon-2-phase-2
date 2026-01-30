# Hackathon Phase-2 – Secure Todo Application

## Project Overview
A full-stack secure todo application built with:
- Frontend: Next.js (App Router), React, Tailwind CSS
- Backend: FastAPI
- Database: Neon PostgreSQL
- Auth: JWT based authentication
- ORM: SQLModel / SQLAlchemy

## Features
- User authentication (sign up, sign in)
- Secure JWT-based authentication
- Todo CRUD operations
- Responsive UI with Tailwind CSS
- Neon PostgreSQL database with proper schema

## Tech Stack
- **Frontend**: Next.js 14, React, Tailwind CSS
- **Backend**: FastAPI, Python 3.11+
- **Database**: Neon PostgreSQL (compatible with PostgreSQL)
- **Authentication**: JWT tokens
- **ORM**: SQLModel with SQLAlchemy
- **Styling**: Tailwind CSS

## Database Schema

### Users Table
- `id` (UUID, Primary Key) - Unique identifier for each user
- `email` (TEXT, UNIQUE) - User's email address
- `name` (TEXT) - User's full name
- `password_hash` (TEXT) - Hashed password
- `created_at` (TIMESTAMP) - Account creation timestamp
- `updated_at` (TIMESTAMP) - Last update timestamp

### Todos Table
- `id` (UUID, Primary Key) - Unique identifier for each todo
- `title` (TEXT) - Title of the todo
- `description` (TEXT, NULLABLE) - Optional description
- `completed` (BOOLEAN) - Completion status
- `user_id` (UUID, Foreign Key) - References users table
- `created_at` (TIMESTAMP) - Creation timestamp
- `updated_at` (TIMESTAMP) - Last update timestamp

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login a user

### Todos
- `GET /users/{user_id}/todos` - Get all todos for a user
- `POST /users/{user_id}/todos` - Create a new todo for a user
- `GET /users/{user_id}/todos/{todo_id}` - Get a specific todo
- `PUT /users/{user_id}/todos/{todo_id}` - Update a specific todo
- `DELETE /users/{user_id}/todos/{todo_id}` - Delete a specific todo

## Setup Instructions

### Backend Setup
1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database connection details
```

5. Run the application:
```bash
cd src
python -m uvicorn main:app --reload
```

### Frontend Setup
1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set up environment variables:
```bash
cp .env.example .env.local
# Edit .env.local with your backend API URL
```

4. Run the development server:
```bash
npm run dev
```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://username:password@localhost:5432/dbname
JWT_SECRET=your-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DELTA=86400
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

## Security Features
- JWT-based authentication
- Password hashing with bcrypt
- Input sanitization
- Rate limiting on auth endpoints
- SQL injection prevention through ORM
- CORS policy configured

## Folder Structure
```
backend/
├── src/
│   ├── api/           # API route definitions
│   ├── models/        # Database models
│   ├── services/      # Business logic
│   ├── middleware/    # Authentication and security middleware
│   ├── utils/         # Utility functions
│   ├── config.py      # Configuration settings
│   ├── database.py    # Database connection
│   └── main.py        # Application entry point
├── requirements.txt
└── README.md

frontend/
├── src/
│   ├── app/           # Next.js App Router pages
│   ├── components/    # Reusable UI components
│   ├── providers/     # Context providers
│   ├── lib/           # Utilities and API clients
│   └── services/      # Service layer
├── public/
├── package.json
└── tailwind.config.js
```

## Development Notes
- The application uses UUIDs for user and todo IDs
- All API endpoints are protected with JWT authentication
- The frontend handles token storage and automatic refresh
- Database migrations are handled through Alembic
- Neon PostgreSQL is used for cloud database hosting