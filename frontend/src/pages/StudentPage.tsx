import React from 'react';
import ChatInterface from '../components/ChatInterface';

interface StudentPageProps {
  userId: number;
  onLogout: () => void;
}

const StudentPage: React.FC<StudentPageProps> = ({ userId, onLogout }) => {
  return (
    <div className="min-h-screen bg-gray-100">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 py-4 sm:px-6 lg:px-8 flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold text-gray-900">Student Dashboard</h1>
            <p className="text-sm text-gray-600">Ask questions about your study materials</p>
          </div>
          <button
            onClick={onLogout}
            className="bg-red-600 text-white px-4 py-2 rounded-lg hover:bg-red-700 transition-colors"
          >
            Logout
          </button>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
        <div className="h-[calc(100vh-200px)]">
          <ChatInterface userId={userId} />
        </div>
      </main>
    </div>
  );
};

export default StudentPage;
