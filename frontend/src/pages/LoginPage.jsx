// frontend/src/pages/LoginPage.jsx
'use client';

import React from 'react';
import { LoginForm } from '../components/AuthComponents';
import { useRouter } from 'next/navigation';
import { setCurrentUser } from '../lib/auth';

const LoginPage = () => {
  const router = useRouter();

  const handleLogin = (token) => {
    // Redirect to dashboard or home page after successful login
    router.push('/tasks');
  };


  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full space-y-8">
        <div>
          <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
            Sign in to your account
          </h2>
          <p className="mt-2 text-center text-sm text-gray-600">
            Or{' '}
            <a href="/register" className="font-medium text-blue-600 hover:text-blue-500">
              create a new account
            </a>
          </p>
        </div>
        <LoginForm onLogin={handleLogin} />
      </div>
    </div>
  );
};

export default LoginPage;