// frontend/src/components/todos/TodoList.js
'use client';

import { useState, useEffect } from 'react';
import { useAuth } from '../../providers/AuthProvider';
import apiClient from '../../services/api';
import TodoForm from './TodoForm';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/Card';
import { Button } from '../ui/Button';

export default function TodoList() {
  const [todos, setTodos] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [editingId, setEditingId] = useState(null);
  const [editForm, setEditForm] = useState({ title: '', description: '', completed: false });
  const { user } = useAuth();

  useEffect(() => {
    fetchTodos();
  }, []);

  const fetchTodos = async () => {
    try {
      setLoading(true);
      const response = await apiClient.get('/todos');
      setTodos(response.data);
    } catch (err) {
      setError('Failed to fetch todos');
      console.error('Error fetching todos:', err);
    } finally {
      setLoading(false);
    }
  };

  const addTodo = async (todoData) => {
    try {
      const response = await apiClient.post('/todos', todoData);
      setTodos([...todos, response.data]);
    } catch (err) {
      console.error('Error adding todo:', err);
    }
  };

  const updateTodo = async (id, updatedData) => {
    try {
      const response = await apiClient.put(`/todos/${id}`, updatedData);
      setTodos(todos.map(todo =>
        todo.id === id ? response.data : todo
      ));
      setEditingId(null);
    } catch (err) {
      console.error('Error updating todo:', err);
    }
  };

  const deleteTodo = async (id) => {
    try {
      await apiClient.delete(`/todos/${id}`);
      setTodos(todos.filter(todo => todo.id !== id));
    } catch (err) {
      console.error('Error deleting todo:', err);
    }
  };

  const startEditing = (todo) => {
    setEditingId(todo.id);
    setEditForm({
      title: todo.title,
      description: todo.description || '',
      completed: todo.completed
    });
  };

  const handleEditChange = (e) => {
    const { name, value, type, checked } = e.target;
    setEditForm(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
  };

  const saveEdit = () => {
    updateTodo(editingId, editForm);
  };

  if (loading) return (
    <div className="flex justify-center items-center h-64">
      <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-indigo-500"></div>
    </div>
  );

  if (error) return (
    <div className="bg-white rounded-lg shadow p-6">
      <div className="text-center py-10">
        <div className="text-red-500 text-xl font-medium mb-2">Error loading todos</div>
        <p className="text-gray-600 mb-4">{error}</p>
        <Button onClick={fetchTodos}>Try Again</Button>
      </div>
    </div>
  );

  return (
    <div className="space-y-8">
      <Card className="border-0 shadow-sm">
        <CardHeader className="p-4 pb-2">
          <CardTitle className="text-xl font-semibold">Add New Todo</CardTitle>
        </CardHeader>
        <CardContent className="p-4 pt-0">
          <TodoForm onAddTodo={addTodo} />
        </CardContent>
      </Card>

      <Card className="border-0 shadow-sm">
        <CardHeader className="p-4 pb-2">
          <CardTitle className="text-xl font-semibold">My Todo List</CardTitle>
        </CardHeader>
        <CardContent className="p-4 pt-0">
          {todos.length === 0 ? (
            <div className="text-center py-12">
              <div className="mx-auto w-24 h-24 bg-indigo-100 rounded-full flex items-center justify-center mb-4">
                <span className="text-4xl">📝</span>
              </div>
              <h3 className="text-lg font-medium text-gray-900 mb-1">No todos yet</h3>
              <p className="text-gray-500">Get started by creating a new todo.</p>
            </div>
          ) : (
            <div className="overflow-hidden border border-gray-200 rounded-lg">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider w-12">
                      Status
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Title
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Description
                    </th>
                    <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider w-24">
                      Actions
                    </th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {todos.map(todo => (
                    <tr key={todo.id} className={todo.completed ? 'bg-gray-50' : 'bg-white'}>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <input
                          type="checkbox"
                          checked={todo.completed}
                          onChange={(e) => updateTodo(todo.id, { ...todo, completed: e.target.checked })}
                          className="h-5 w-5 text-indigo-600 rounded focus:ring-indigo-500"
                        />
                      </td>
                      <td className="px-6 py-4">
                        {editingId === todo.id ? (
                          <input
                            type="text"
                            name="title"
                            value={editForm.title}
                            onChange={handleEditChange}
                            className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
                          />
                        ) : (
                          <div className={`font-medium ${todo.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
                            {todo.title}
                          </div>
                        )}
                      </td>
                      <td className="px-6 py-4">
                        {editingId === todo.id ? (
                          <textarea
                            name="description"
                            value={editForm.description}
                            onChange={handleEditChange}
                            className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500"
                            rows="2"
                          />
                        ) : (
                          <div className={`text-gray-600 ${todo.completed ? 'line-through' : ''}`}>
                            {todo.description || <span className="text-gray-400">No description</span>}
                          </div>
                        )}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium flex space-x-2">
                        {editingId === todo.id ? (
                          <div className="flex space-x-2">
                            <button
                              onClick={saveEdit}
                              className="text-green-600 hover:text-green-900 font-medium"
                            >
                              Save
                            </button>
                            <button
                              onClick={() => setEditingId(null)}
                              className="text-gray-600 hover:text-gray-900 font-medium"
                            >
                              Cancel
                            </button>
                          </div>
                        ) : (
                          <div className="flex space-x-2">
                            <button
                              onClick={() => startEditing(todo)}
                              className="text-indigo-600 hover:text-indigo-900 font-medium"
                            >
                              Edit
                            </button>
                            <button
                              onClick={() => deleteTodo(todo.id)}
                              className="text-red-600 hover:text-red-900 font-medium"
                            >
                              Delete
                            </button>
                          </div>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}