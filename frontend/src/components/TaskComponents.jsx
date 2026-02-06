// frontend/src/components/TaskComponents.jsx
'use client';

import React, { useState, useEffect } from 'react';
import apiService from '../services/api';
import { getUserIdFromToken } from '../lib/auth';

// Task List Component
export const TaskList = ({ userId }) => {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchTasks();
  }, [userId]);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const allTasks = await apiService.getTodos(userId);
      // Filter tasks for the current user
      const userTasks = allTasks.filter(task => task.user_id === userId);
      setTasks(userTasks);
    } catch (err) {
      setError(err.message || 'Failed to fetch tasks');
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div>Loading tasks...</div>;
  if (error) return <div className="text-red-500">Error: {error}</div>;

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold">Your Tasks</h2>
      {tasks.length === 0 ? (
        <p>You have no tasks yet.</p>
      ) : (
        <ul className="space-y-2">
          {tasks.map((task) => (
            <li key={task.id} className="border p-3 rounded flex justify-between items-center">
              <div>
                <h3 className={`font-medium ${task.completed ? 'line-through text-gray-500' : ''}`}>
                  {task.title}
                </h3>
                {task.description && <p className="text-sm text-gray-600">{task.description}</p>}
                {task.due_date && (
                  <p className="text-xs text-gray-500">Due: {new Date(task.due_date).toLocaleDateString()}</p>
                )}
              </div>
              <TaskActions task={task} onUpdate={fetchTasks} />
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

// Task Form Component
export const TaskForm = ({ userId, onTaskCreated }) => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [dueDate, setDueDate] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!title.trim()) {
      setError('Title is required');
      return;
    }

    try {
      const taskData = {
        title: title.trim(),
        description: description.trim(),
        due_date: dueDate || undefined,
        user_id: userId  // Include user_id in the request
      };

      await apiService.createTodo(taskData);
      setTitle('');
      setDescription('');
      setDueDate('');
      setError('');

      if (onTaskCreated) {
        onTaskCreated();
      }
    } catch (err) {
      setError(err.message || 'Failed to create task');
    }
  };

  return (
    <div className="mb-6">
      <h2 className="text-xl font-semibold mb-3">Create New Task</h2>
      {error && <div className="mb-3 p-2 bg-red-100 text-red-700 rounded">{error}</div>}
      <form onSubmit={handleSubmit} className="space-y-3">
        <div>
          <label htmlFor="title" className="block text-sm font-medium text-gray-700">
            Title *
          </label>
          <input
            id="title"
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            required
          />
        </div>
        <div>
          <label htmlFor="description" className="block text-sm font-medium text-gray-700">
            Description
          </label>
          <textarea
            id="description"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            rows="3"
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
        <div>
          <label htmlFor="dueDate" className="block text-sm font-medium text-gray-700">
            Due Date
          </label>
          <input
            id="dueDate"
            type="date"
            value={dueDate}
            onChange={(e) => setDueDate(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>
        <button
          type="submit"
          className="bg-blue-500 hover:bg-blue-600 text-white font-medium py-2 px-4 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
        >
          Add Task
        </button>
      </form>
    </div>
  );
};

// Task Actions Component
const TaskActions = ({ task, onUpdate }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [editTitle, setEditTitle] = useState(task.title);
  const [editDescription, setEditDescription] = useState(task.description || '');
  const [editDueDate, setEditDueDate] = useState(task.due_date || '');

  const handleUpdate = async (e) => {
    e.preventDefault();
    
    try {
      const updateData = {
        title: editTitle,
        description: editDescription,
        due_date: editDueDate || undefined,
        completed: task.completed  // Preserve the completed status
      };

      await apiService.updateTodo(task.id, updateData);
      setIsEditing(false);
      if (onUpdate) onUpdate();
    } catch (err) {
      alert(err.message || 'Failed to update task');
    }
  };

  const handleToggleComplete = async () => {
    try {
      const updateData = {
        title: task.title,
        description: task.description,
        due_date: task.due_date,
        completed: !task.completed  // Toggle the completed status
      };

      await apiService.updateTodo(task.id, updateData);
      if (onUpdate) onUpdate();
    } catch (err) {
      alert(err.message || 'Failed to update task');
    }
  };

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      try {
        await apiService.deleteTodo(task.id);
        if (onUpdate) onUpdate();
      } catch (err) {
        alert(err.message || 'Failed to delete task');
      }
    }
  };

  if (isEditing) {
    return (
      <form onSubmit={handleUpdate} className="flex flex-col gap-2 min-w-[200px]">
        <input
          type="text"
          value={editTitle}
          onChange={(e) => setEditTitle(e.target.value)}
          className="text-sm px-2 py-1 border rounded"
        />
        <button
          type="submit"
          className="text-xs bg-green-500 text-white px-2 py-1 rounded"
        >
          Save
        </button>
        <button
          type="button"
          onClick={() => setIsEditing(false)}
          className="text-xs bg-gray-500 text-white px-2 py-1 rounded"
        >
          Cancel
        </button>
      </form>
    );
  }

  return (
    <div className="flex gap-2">
      <button
        onClick={handleToggleComplete}
        className={`text-xs px-2 py-1 rounded ${
          task.completed ? 'bg-yellow-500 text-white' : 'bg-gray-200'
        }`}
      >
        {task.completed ? 'Completed' : 'Mark Done'}
      </button>
      <button
        onClick={() => setIsEditing(true)}
        className="text-xs bg-blue-500 text-white px-2 py-1 rounded"
      >
        Edit
      </button>
      <button
        onClick={handleDelete}
        className="text-xs bg-red-500 text-white px-2 py-1 rounded"
      >
        Delete
      </button>
    </div>
  );
};