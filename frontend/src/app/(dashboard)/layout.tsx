// src/app/(dashboard)/layout.tsx
'use client';

import { useAuth } from '@/providers/AuthProvider';
import { redirect } from 'next/navigation';
import Sidebar from '@/components/Sidebar';

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const { user, loading } = useAuth();

  if (!loading && !user) {
    redirect('/signin');
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p>Loading...</p>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 flex">
      <Sidebar />
      <div className="flex-1 md:ml-64">
        <div className="py-6 sm:px-6 lg:px-8">
          {children}
        </div>
      </div>
    </div>
  );
}