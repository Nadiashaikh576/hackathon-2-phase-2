# Quickstart Guide: Todo App Authentication & User Isolation

## Overview
This guide provides a quick introduction to getting started with the Todo application's authentication and user isolation features.

## Prerequisites
- Node.js 18+ for the frontend
- Python 3.11+ for the backend
- Better Auth configured with JWT support
- FastAPI backend with JWT verification middleware
- Environment variable `BETTER_AUTH_SECRET` set

## Setting Up the Frontend (Next.js)

1. Install Better Auth in your Next.js project:
```bash
npm install better-auth
```

2. Configure Better Auth with JWT support:
```javascript
// lib/auth.js
import { betterAuth } from "better-auth";
import { jwt } from "better-auth/plugins";

export const auth = betterAuth({
  plugins: [
    jwt({
      secret: process.env.BETTER_AUTH_SECRET || "your-secret-key",
    })
  ],
  // other configuration options
});
```

3. Implement signup and signin UI components that handle JWT tokens securely.

4. Configure API requests to include the JWT token in the Authorization header:
```javascript
const response = await fetch('/api/tasks', {
  headers: {
    'Authorization': `Bearer ${jwtToken}`,
  },
});
```

## Setting Up the Backend (FastAPI)

1. Install required dependencies:
```bash
pip install fastapi pyjwt python-multipart
```

2. Create JWT verification middleware:
```python
from fastapi import HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from datetime import datetime

security = HTTPBearer()

def verify_jwt_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

3. Apply the middleware to protected endpoints and validate user ownership of resources.

## Testing the Authentication Flow

1. Register a new user via the `/auth/register` endpoint
2. Login to receive a JWT token via the `/auth/login` endpoint
3. Use the JWT token in the Authorization header for protected API requests
4. Verify that users can only access their own tasks

## Security Best Practices

- Always validate JWT tokens on the backend before processing requests
- Never trust user IDs sent from the frontend without JWT verification
- Ensure JWT tokens have appropriate expiration times
- Store the `BETTER_AUTH_SECRET` securely as an environment variable
- Return 401 Unauthorized for invalid or missing tokens
- Validate resource ownership on every request to protected endpoints