import React from 'react';

interface LayoutProps {
  children: React.ReactNode;
}

const Layout: React.FC<LayoutProps> = ({ children }) => {
  return (
    <div className="min-h-screen bg-gray-100 flex flex-col animate-fade-in">
      <header className="bg-white shadow p-4">
        <h1 className="text-2xl font-bold text-gray-800">Legal Contract Analyzer</h1>
      </header>
      <main className="flex-grow container mx-auto p-4">
        {children}
      </main>
      <footer className="bg-gray-800 text-white p-4 text-center">
        © 2025 Legal Contract Analyzer
      </footer>
    </div>
  );
};

export default Layout;