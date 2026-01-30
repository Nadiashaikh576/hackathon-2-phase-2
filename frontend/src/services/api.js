// frontend/src/services/api.js
import { getAuthHeaders, makeAuthenticatedRequest, getToken } from '../lib/auth';

// Base API service to handle authenticated requests
class ApiService {
  constructor(baseURL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000') {
    this.baseURL = baseURL;
  }

  // Generic method to make authenticated requests
  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    const token = getToken();
    
    const headers = {
      ...getAuthHeaders(),
      ...options.headers
    };

    const config = {
      ...options,
      headers
    };

    try {
      const response = await fetch(url, config);
      
      // Handle 401 Unauthorized responses
      if (response.status === 401) {
        // Remove the invalid token
        if (typeof window !== 'undefined') {
          localStorage.removeItem('authToken');
        }
        throw new Error('Unauthorized: Invalid or expired token');
      }
      
      return response;
    } catch (error) {
      console.error(`API request error for ${url}:`, error);
      throw error;
    }
  }

  // Authentication methods
  async login(email, password) {
    const response = await fetch(`${this.baseURL}/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ email, password }),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Login failed');
    }

    const data = await response.json();

    // Store token and user data
    if (typeof window !== 'undefined') {
      localStorage.setItem('authToken', data.access_token || data.token);
      localStorage.setItem('userData', JSON.stringify(data.user || { email }));
    }

    return data;
  }

  async register(userData) {
    const response = await fetch(`${this.baseURL}/auth/register`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(userData),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.detail || 'Registration failed');
    }

    const data = await response.json();

    // Store token and user data
    if (typeof window !== 'undefined') {
      localStorage.setItem('authToken', data.access_token || data.token);
      localStorage.setItem('userData', JSON.stringify(data.user || { email: userData.email }));
    }

    return data;
  }

  async logout() {
    // Clear the stored authentication data
    if (typeof window !== 'undefined') {
      localStorage.removeItem('authToken');
      localStorage.removeItem('userData');
    }
  }

  // Todo-related methods (matching backend endpoints)
  async getTodos() {
    const response = await this.request('/todos', {
      method: 'GET',
    });

    if (!response.ok) {
      throw new Error('Failed to fetch todos');
    }

    return await response.json();
  }

  async createTodo(todoData) {
    const response = await this.request('/todos', {
      method: 'POST',
      body: JSON.stringify(todoData),
    });

    if (!response.ok) {
      throw new Error('Failed to create todo');
    }

    return await response.json();
  }

  async updateTodo(id, todoData) {
    const response = await this.request(`/todos/${id}`, {
      method: 'PUT',
      body: JSON.stringify(todoData),
    });

    if (!response.ok) {
      throw new Error('Failed to update todo');
    }

    return await response.json();
  }

  async deleteTodo(id) {
    const response = await this.request(`/todos/${id}`, {
      method: 'DELETE',
    });

    if (!response.ok) {
      throw new Error('Failed to delete todo');
    }

    return await response.json();
  }
}

// Export a singleton instance
const apiService = new ApiService();
export default apiService;