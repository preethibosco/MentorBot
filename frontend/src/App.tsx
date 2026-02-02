import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import UserSelector from './components/UserSelector';
import StudentPage from './pages/StudentPage';
import EducatorPage from './pages/EducatorPage';

type UserRole = 'student' | 'educator';

function App() {
  const [userId, setUserId] = useState<number | null>(null);
  const [userRole, setUserRole] = useState<UserRole>('student');

  const handleUserSelect = (id: number) => {
    setUserId(id);
  };

  const handleLogout = () => {
    setUserId(null);
  };

  const handleRoleChange = (role: UserRole) => {
    setUserRole(role);
  };

  if (!userId) {
    return <UserSelector onUserSelect={handleUserSelect} />;
  }

  return (
    <Router>
      {/* Role Selector */}
      <div className="fixed top-4 right-4 z-50">
        <div className="bg-white rounded-lg shadow-lg p-2 flex space-x-2">
          <button
            onClick={() => handleRoleChange('student')}
            className={`px-4 py-2 rounded-lg transition-colors ${
              userRole === 'student'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            Student View
          </button>
          <button
            onClick={() => handleRoleChange('educator')}
            className={`px-4 py-2 rounded-lg transition-colors ${
              userRole === 'educator'
                ? 'bg-blue-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            Educator View
          </button>
        </div>
      </div>

      <Routes>
        <Route
          path="/"
          element={
            userRole === 'student' ? (
              <StudentPage userId={userId} onLogout={handleLogout} />
            ) : (
              <EducatorPage userId={userId} onLogout={handleLogout} />
            )
          }
        />
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </Router>
  );
}

export default App;
