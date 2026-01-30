// frontend/src/pages/TasksPage.jsx
'use client';

import React from 'react';
import { TaskList, TaskForm } from '../components/TaskComponents';
import { getUserIdFromToken } from '../lib/auth';

const TasksPage = () => {
  // Get the user ID from the stored token
  const userId = getUserIdFromToken();

  if (!userId) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-md w-full space-y-8">
          <div className="text-center">
            <h2 className="text-2xl font-bold text-gray-900">Access Denied</h2>
            <p className="mt-2 text-gray-600">
              Please log in to access your tasks.
            </p>
            <a 
              href="/login" 
              className="mt-4 inline-block bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-4 rounded"
            >
              Go to Login
            </a>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-3xl mx-auto">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900">My Tasks</h1>
          <p className="mt-2 text-gray-600">Manage your tasks securely</p>
        </div>
        
        <div className="bg-white shadow rounded-lg p-6">
          <TaskForm userId={parseInt(userId)} />
          <TaskList userId={parseInt(userId)} />
        </div>
      </div>
    </div>
  );
};

export default TasksPage;