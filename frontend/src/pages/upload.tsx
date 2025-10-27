import React, { useState } from 'react';
import Layout from '../components/layout';
import FileUpload from '../components/file-upload';
import { uploadDocument } from '../services/document';

const UploadPage: React.FC = () => {
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [message, setMessage] = useState<string>('');
  const [isUploading, setIsUploading] = useState<boolean>(false);

  const handleFileSelect = (file: File | null) => {
    setSelectedFile(file);
    setMessage('');
  };

  const handleUpload = async () => {
    if (!selectedFile) {
      setMessage('Please select a file first.');
      return;
    }

    // FR-003: Enforce file size limit of 100MB
    if (selectedFile.size > 100 * 1024 * 1024) {
      setMessage('File size exceeds 100MB limit.');
      return;
    }

    // FR-002: Support PDF, DOCX, TXT
    const allowedTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain'];
    if (!allowedTypes.includes(selectedFile.type)) {
      setMessage('Unsupported file type. Only PDF, DOCX, and TXT are allowed.');
      return;
    }

    setIsUploading(true);
    try {
      setMessage('Uploading...');
      await uploadDocument(selectedFile);
      setMessage('Document uploaded successfully!');
      setSelectedFile(null);
    } catch (error) {
      setMessage(`Upload failed: ${(error as Error).message}`);
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <Layout>
      <div className="flex flex-col items-center justify-center py-8">
        <h2 className="text-3xl font-bold mb-6">Upload Document</h2>
        <div className="bg-white p-8 rounded-lg shadow-md w-full max-w-md">
          <FileUpload onFileSelect={handleFileSelect} message={message} />
          <button
            onClick={handleUpload}
            disabled={!selectedFile || isUploading}
            className="mt-6 w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 disabled:bg-blue-300"
          >
            {isUploading ? 'Uploading...' : 'Upload'}
          </button>
        </div>
      </div>
    </Layout>
  );
};

export default UploadPage;