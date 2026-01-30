# Quickstart Guide: Todo Frontend Interface & API Integration

## Overview
This guide provides a quick introduction to setting up and using the Todo frontend interface with secure API integration.

## Prerequisites
- Node.js 18+ 
- npm or yarn package manager
- Access to the backend API (FastAPI server running)
- Better Auth configured for frontend authentication

## Setting Up the Frontend (Next.js + Better Auth)

1. Initialize the Next.js project:
```bash
npx create-next-app@latest todo-frontend
cd todo-frontend
```

2. Install required dependencies:
```bash
npm install better-auth axios react-icons
# For styling
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

3. Configure environment variables:
```bash
# .env.local
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3001
```

4. Set up the API service for communicating with the backend:
```javascript
// src/lib/api.js
import axios from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor to add JWT token to requests
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Interceptor to handle 401 responses
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Remove invalid token and redirect to login
      localStorage.removeItem('authToken');
      window.location.href = '/signin';
    }
    return Promise.reject(error);
  }
);

export default apiClient;
```

5. Create authentication context:
```javascript
// src/context/AuthContext.js
import { createContext, useContext, useState, useEffect } from 'react';

const AuthContext = createContext();

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is logged in on initial load
    const token = localStorage.getItem('authToken');
    if (token) {
      // Verify token and get user info from backend
      // Implementation depends on your backend's user endpoint
    }
    setLoading(false);
  }, []);

  const login = (userData, token) => {
    setUser(userData);
    localStorage.setItem('authToken', token);
  };

  const logout = () => {
    setUser(null);
    localStorage.removeItem('authToken');
  };

  const value = {
    user,
    login,
    logout,
    loading
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};
```

6. Create the Todo service:
```javascript
// src/lib/services/todoService.js
import apiClient from '../api';

export const todoService = {
  // Get all todos for the authenticated user
  getTodos: async (userId) => {
    const response = await apiClient.get(`/users/${userId}/todos`);
    return response.data;
  },

  // Create a new todo
  createTodo: async (userId, todoData) => {
    const response = await apiClient.post(`/users/${userId}/todos`, todoData);
    return response.data;
  },

  // Update a todo
  updateTodo: async (userId, todoId, todoData) => {
    const response = await apiClient.put(`/users/${userId}/todos/${todoId}`, todoData);
    return response.data;
  },

  // Delete a todo
  deleteTodo: async (userId, todoId) => {
    const response = await apiClient.delete(`/users/${userId}/todos/${todoId}`);
    return response.data;
  }
};
```

## Testing the Frontend

1. Start the development server:
```bash
npm run dev
```

2. Navigate to the signup page to create an account
3. Sign in with your credentials
4. Create, view, update, and delete todos to test functionality

## Security Best Practices

- Store JWT tokens securely in localStorage or sessionStorage
- Always include Authorization header with JWT token in API requests
- Implement proper error handling for authentication failures
- Validate user identity based on JWT payload
- Redirect unauthenticated users to sign-in page
- Implement token expiration handling
- Sanitize all user inputs before sending to the API