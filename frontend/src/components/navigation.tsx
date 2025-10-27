import Link from 'next/link';
import React from 'react';

const Navigation: React.FC = () => {
  return (
    <nav className="bg-gray-800 p-4">
      <ul className="flex space-x-4">
        <li>
          <Link href="/" className="text-white hover:text-gray-300">
            Home
          </Link>
        </li>
        <li>
          <Link href="/upload" className="text-white hover:text-gray-300">
            Upload Document
          </Link>
        </li>
      </ul>
    </nav>
  );
};

export default Navigation;
