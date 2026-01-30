// src/app/page.tsx
import React from 'react';
import Link from 'next/link';
import { Button } from '../components/ui/Button';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 to-blue-100">
      <div className="container mx-auto px-4 py-16">
        <div className="max-w-3xl mx-auto text-center">
          <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
            Welcome to <span className="text-indigo-600">TodoApp</span>
          </h1>
          <p className="text-lg text-gray-600 mb-10 max-w-2xl mx-auto">
            A secure and intuitive todo application with user authentication and privacy-focused design.
            Organize your tasks efficiently and stay productive.
          </p>

          <div className="flex flex-col sm:flex-row justify-center gap-4">
            <Link href="/signin">
              <Button variant="outline" size="lg" className="px-6 py-3 text-base">
                Sign In
              </Button>
            </Link>
            <Link href="/signup">
              <Button size="lg" className="px-6 py-3 text-base bg-indigo-600 hover:bg-indigo-700">
                Get Started
              </Button>
            </Link>
          </div>
        </div>

        <div className="mt-20 max-w-4xl mx-auto bg-white rounded-xl shadow-lg p-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center p-6">
              <div className="w-16 h-16 bg-indigo-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl">🔒</span>
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">Secure & Private</h3>
              <p className="text-gray-600">Your data is protected with industry-standard encryption and privacy controls.</p>
            </div>
            <div className="text-center p-6">
              <div className="w-16 h-16 bg-indigo-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl">📱</span>
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">Cross-Platform</h3>
              <p className="text-gray-600">Access your todos from any device with our responsive web application.</p>
            </div>
            <div className="text-center p-6">
              <div className="w-16 h-16 bg-indigo-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-2xl">⚡</span>
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">Lightning Fast</h3>
              <p className="text-gray-600">Built for performance with instant sync and smooth user experience.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}