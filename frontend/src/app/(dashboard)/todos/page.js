// frontend/src/app/(dashboard)/todos/page.js
'use client';

import { useAuth } from '../../../providers/AuthProvider';
import TodoList from '../../../components/todos/TodoList';
import { useRouter } from 'next/navigation';

export default function TodosPage() {
  const { user, loading } = useAuth();
  const router = useRouter();

  // Redirect to signin if not authenticated
  if (!loading && !user) {
    router.replace('/signin'); // Use replace instead of push to avoid back button issues
    return null;
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p>Loading...</p>
      </div>
    );
  }

  return (
    <div className="bg-gray-50">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="pb-6">
          <div className="mb-6">
            <h1 className="text-3xl font-bold text-gray-900">Todo Dashboard</h1>
            <p className="mt-2 text-gray-600">Welcome back, {user?.name || user?.email}!</p>
          </div>
          <div className="bg-white shadow rounded-lg p-6">
            <TodoList />
          </div>
        </div>
      </div>
    </div>
  );
}