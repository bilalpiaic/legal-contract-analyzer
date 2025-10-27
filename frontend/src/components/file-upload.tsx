import React, { useState } from 'react';

interface FileUploadProps {
  onFileSelect: (file: File | null) => void;
  message?: string;
}

const FileUpload: React.FC<FileUploadProps> = ({ onFileSelect, message }) => {
  const [selectedFileName, setSelectedFileName] = useState<string | null>(null);

  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    if (event.target.files && event.target.files[0]) {
      const file = event.target.files[0];
      setSelectedFileName(file.name);
      onFileSelect(file);
    } else {
      setSelectedFileName(null);
      onFileSelect(null);
    }
  };

  return (
    <div className="flex flex-col items-center">
      <input
        type="file"
        onChange={handleFileChange}
        className="block w-full text-sm text-gray-500
          file:mr-4 file:py-2 file:px-4
          file:rounded-full file:border-0
          file:text-sm file:font-semibold
          file:bg-blue-50 file:text-blue-700
          hover:file:bg-blue-100"
      />
      {selectedFileName && (
        <p className="mt-4 text-gray-700">Selected file: {selectedFileName}</p>
      )}
      {message && (
        <p className="mt-4 text-center text-sm font-medium text-gray-700">{message}</p>
      )}
    </div>
  );
};

export default FileUpload;
