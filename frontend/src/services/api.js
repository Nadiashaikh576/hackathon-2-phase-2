// // frontend/src/services/api.js
// import { getAuthHeaders, getToken } from '../lib/auth';

// // Base API service to handle authenticated requests
// class ApiService {
//   constructor(baseURL = 'http://localhost:8000') {
//     this.baseURL = baseURL;
//   }

//   // Generic method to make authenticated requests
//   async request(endpoint, options = {}) {
//     const url = `${this.baseURL}${endpoint}`;

//     const headers = {
//       ...getAuthHeaders(),
//       ...options.headers
//     };

//     const config = {
//       ...options,
//       headers
//     };

//     try {
//       const response = await fetch(url, config);

//       // Handle 401 Unauthorized responses
//       if (response.status === 401) {
//         // Remove the invalid token
//         if (typeof window !== 'undefined') {
//           localStorage.removeItem('authToken');
//         }
//         throw new Error('Unauthorized: Invalid or expired token');
//       }

//       return response;
//     } catch (error) {
//       // Handle network errors that cause "Failed to fetch"
//       if (error instanceof TypeError && error.message.includes('fetch')) {
//         console.error(`Network error when requesting ${url}:`, error);
//         throw new Error('Network error: Failed to connect to the server. Please check your connection and try again.');
//       }

//       console.error(`API request error for ${url}:`, error);
//       throw error;
//     }
//   }

  
//   // Authentication methods
//   async login(email, password) {
//     try {
//       const response = await fetch(`${this.baseURL}/auth/login`, {
//         method: 'POST',
//         headers: {
//           'Content-Type': 'application/json',
//         },
//         body: JSON.stringify({ email, password }),
//       });

//       if (!response.ok) {
//         const errorData = await response.json();
//         throw new Error(errorData.detail || 'Login failed');
//       }

//       const data = await response.json();

//       // Store token and user data
//       if (typeof window !== 'undefined') {
//         localStorage.setItem('authToken', data.access_token || data.token);
//         localStorage.setItem('userData', JSON.stringify(data.user || { email }));
//       }

//       return data;
//     } catch (error) {
//       if (error instanceof TypeError && error.message.includes('fetch')) {
//         console.error('Network error during login:', error);
//         throw new Error('Network error: Failed to connect to the server. Please check your connection and try again.');
//       }
//       throw error;
//     }
//   }

//   async register(userData) {
//     try {
//       const response = await fetch(`${this.baseURL}/auth/register`, {
//         method: 'POST',
//         headers: {
//           'Content-Type': 'application/json',
//         },
//         body: JSON.stringify(userData),
//       });

//       if (!response.ok) {
//         const errorData = await response.json();
//         throw new Error(errorData.detail || 'Registration failed');
//       }

//       const data = await response.json();

//       // Store token and user data
//       if (typeof window !== 'undefined') {
//         localStorage.setItem('authToken', data.access_token || data.token);
//         localStorage.setItem('userData', JSON.stringify(data.user || { email: userData.email }));
//       }

//       return data;
//     } catch (error) {
//       if (error instanceof TypeError && error.message.includes('fetch')) {
//         console.error('Network error during registration:', error);
//         throw new Error('Network error: Failed to connect to the server. Please check your connection and try again.');
//       }
//       throw error;
//     }
//   }

//   async logout() {
//     // Clear the stored authentication data
//     if (typeof window !== 'undefined') {
//       localStorage.removeItem('authToken');
//       localStorage.removeItem('userData');
//     }
//   }

//   // Todo-related methods (matching backend endpoints)
//   async getTodos() {
//     try {
//       const response = await this.request('/todos', {
//         method: 'GET',
//       });

//       if (!response.ok) {
//         throw new Error('Failed to fetch todos');
//       }

//       const todos = await response.json();
//       return todos;
//     } catch (error) {
//       if (error instanceof TypeError && error.message.includes('fetch')) {
//         console.error('Network error when fetching todos:', error);
//         throw new Error('Network error: Failed to connect to the server. Please check your connection and try again.');
//       }
//       throw error;
//     }
//   }


//   async createTodo(todoData) {
//   try {
//     const response = await this.request('/todos', {
//       method: 'POST',
//       headers: {
//         'Content-Type': 'application/json',
//       },
//       body: JSON.stringify(todoData),
//     });

//     if (!response.ok) {
//       throw new Error('Failed to create todo');
//     }

//     return await response.json();
//   } catch (error) {
//     if (error instanceof TypeError && error.message.includes('fetch')) {
//       console.error('Network error when creating todo:', error);
//       throw new Error('Network error: Failed to connect to the server. Please check your connection and try again.');
//     }
//     throw error;
//   }
// }


//   async updateTodo(todoId, todoData) {
//     try {
//       const response = await this.request(`/todos/${todoId}`, {
//         method: 'PUT',
//         headers: {
//           'Content-Type': 'application/json',
//         },
//         body: JSON.stringify(todoData),
//       });

//       if (!response.ok) {
//         throw new Error('Failed to update todo');
//       }

//       return await response.json();
//     } catch (error) {
//       if (error instanceof TypeError && error.message.includes('fetch')) {
//         console.error('Network error when updating todo:', error);
//         throw new Error('Network error: Failed to connect to the server. Please check your connection and try again.');
//       }
//       throw error;
//     }
//   }

//   async deleteTodo(todoId) {
//     try {
//       const response = await this.request(`/todos/${todoId}`, {
//         method: 'DELETE',
//       });

//       if (!response.ok) {
//         throw new Error('Failed to delete todo');
//       }

//       return await response.json();
//     } catch (error) {
//       if (error instanceof TypeError && error.message.includes('fetch')) {
//         console.error('Network error when deleting todo:', error);
//         throw new Error('Network error: Failed to connect to the server. Please check your connection and try again.');
//       }
//       throw error;
//     }
//   }
// }

// // Export a singleton instance
// const apiService = new ApiService();
// export default apiService;

// frontend/src/services/api.js
'use client';

import { getAuthHeaders } from '../lib/auth';

// Base API service for your todo app
class ApiService {
  constructor(baseURL = "http://127.0.0.1:8000") {
    this.baseURL = baseURL;
  }

  // Generic request method
  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    const headers = { ...getAuthHeaders(), ...options.headers };
    const config = { ...options, headers };

    try {
      const response = await fetch(url, config);

      // Handle 401 Unauthorized
      if (response.status === 401) {
        if (typeof window !== 'undefined') {
          localStorage.removeItem('authToken');
        }
        throw new Error('Unauthorized: Invalid or expired token');
      }

      return response;
    } catch (error) {
      if (error instanceof TypeError && error.message.includes('fetch')) {
        console.error(`Network error when requesting ${url}:`, error);
        throw new Error('Network error: Failed to connect to the server. Please check your connection.');
      }
      throw error;
    }
  }

  // ========================
  // Authentication Methods
  // ========================

  async login(email, password) {
    const response = await this.request('/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password }),
    });

    const data = await response.json();

    if (typeof window !== 'undefined') {
      localStorage.setItem('authToken', data.access_token || data.token);
      localStorage.setItem('userData', JSON.stringify({ email }));
    }

    return data;
  }

  async register(userData) {
    const response = await this.request('/auth/register', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(userData),
    });

    const data = await response.json();

    if (typeof window !== 'undefined') {
      localStorage.setItem('authToken', data.access_token || data.token);
      localStorage.setItem('userData', JSON.stringify({ email: userData.email }));
    }

    return data;
  }

  async logout() {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('authToken');
      localStorage.removeItem('userData');
    }
  }

  // ========================
  // Todo CRUD Methods
  // ========================

  async getTodos() {
    const response = await this.request('/todos', { method: 'GET' });
    if (!response.ok) throw new Error('Failed to fetch todos');
    return await response.json();
  }

  async createTodo(todoData) {
    const response = await this.request('/todos', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(todoData),
    });
    if (!response.ok) throw new Error('Failed to create todo');
    return await response.json();
  }

  async updateTodo(todoId, todoData) {
    const response = await this.request(`/todos/${todoId}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(todoData),
    });
    if (!response.ok) throw new Error('Failed to update todo');
    return await response.json();
  }

  async deleteTodo(todoId) {
    const response = await this.request(`/todos/${todoId}`, {
      method: 'DELETE',
    });
    if (!response.ok) throw new Error('Failed to delete todo');
    return await response.json();
  }
}

// Export a single instance
const apiService = new ApiService();
export default apiService;
