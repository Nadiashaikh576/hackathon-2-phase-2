# Todo Frontend Interface

This is the frontend implementation for the Todo application with secure authentication and user isolation.

## Features

- User authentication (signup/signin)
- Todo task management (create, read, update, delete)
- Secure API integration with JWT tokens
- Responsive design for desktop and mobile
- User isolation - each user can only access their own tasks

## Tech Stack

- Next.js 16+ with App Router
- React 18+
- Better Auth for authentication
- Tailwind CSS for styling
- Axios for API communication

## Setup

1. Clone the repository
2. Install dependencies: `npm install`
3. Copy `.env.local.example` to `.env.local` and update the values
4. Run the development server: `npm run dev`

## Environment Variables

- `NEXT_PUBLIC_API_BASE_URL`: Base URL for the backend API
- `NEXT_PUBLIC_BETTER_AUTH_URL`: Base URL for the Better Auth service

## Folder Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── (auth)/          # Authentication pages
│   │   │   ├── signup/
│   │   │   └── signin/
│   │   ├── (dashboard)/     # Dashboard pages
│   │   │   └── todos/
│   │   ├── components/      # Reusable components
│   │   │   ├── auth/
│   │   │   └── todos/
│   │   ├── lib/             # Utilities and services
│   │   └── providers/       # React providers
│   ├── styles/
│   └── types/
├── public/
├── package.json
└── next.config.js
```

## API Integration

The frontend communicates with the backend API using REST endpoints:

- `/auth/signup` - Create a new user account
- `/auth/login` - Authenticate a user
- `/users/{user_id}/todos` - Manage todos for a specific user

All authenticated requests include the JWT token in the Authorization header.