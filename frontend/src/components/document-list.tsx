import React from 'react';

interface Document {
  id: string;
  name: string;
  type: string;
  size: number;
  uploadedAt: string;
}

interface DocumentListProps {
  documents: Document[];
  onAnalyze: (documentId: string) => void;
}

const DocumentList: React.FC<DocumentListProps> = ({ documents, onAnalyze }) => {
  return (
    <div className="bg-white p-4 rounded-lg shadow-md w-full">
      <h3 className="text-xl font-bold mb-4">Your Documents</h3>
      {documents.length === 0 ? (
        <p className="text-gray-600">No documents uploaded yet.</p>
      ) : (
        <ul>
          {documents.map((doc) => (
            <li key={doc.id} className="border-b border-gray-200 py-2 flex justify-between items-center">
              <span className="text-gray-800 font-medium">{doc.name}</span>
              <div className="flex items-center space-x-2">
                <span className="text-gray-500 text-sm">{(doc.size / 1024 / 1024).toFixed(2)} MB</span>
                <button
                  onClick={() => onAnalyze(doc.id)}
                  className="bg-blue-500 text-white px-3 py-1 rounded-md text-sm hover:bg-blue-600"
                >
                  Analyze
                </button>
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default DocumentList;