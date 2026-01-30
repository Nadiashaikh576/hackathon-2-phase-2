
import React from 'react';
import './globals.css';
import { AuthProvider } from '../providers/AuthProvider';
import Navbar from '@/components/Navbar';

export const metadata = {
  title: 'Todo App',
  description: 'A secure todo application with user authentication and isolation',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-gray-50">
        <AuthProvider>
          <Navbar />
          <main>
            {children}
          </main>
        </AuthProvider>
      </body>
    </html>
  );
}

