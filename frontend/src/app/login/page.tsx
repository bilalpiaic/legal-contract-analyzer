import React from 'react';

const LoginPage: React.FC = () => {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <div className="bg-white p-8 rounded-lg shadow-md w-full max-w-md text-center">
        <h2 className="text-2xl font-bold mb-6">Login</h2>
        <p className="text-gray-700">This is a placeholder login page.</p>
        <button
          onClick={() => {
            localStorage.setItem('authToken', 'dummy-token');
            window.location.href = '/';
          }}
          className="mt-6 w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700"
        >
          Simulate Login
        </button>
      </div>
    </div>
  );
};

export default LoginPage;
