import { uploadDocument as apiUploadDocument } from './api';

export const uploadDocument = async (file: File) => {
  // Add any document-specific logic here before calling the API
  return apiUploadDocument(file);
};
