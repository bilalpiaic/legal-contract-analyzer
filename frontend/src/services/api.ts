const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

export const uploadDocument = async (file: File) => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await fetch(`${API_BASE_URL}/documents`, {
    method: 'POST',
    body: formData,
  });

  if (!response.ok) {
    throw new Error('Failed to upload document');
  }

  return response.json();
};

export const initiateAnalysis = async (documentId: string) => {
  const response = await fetch(`${API_BASE_URL}/documents/${documentId}/analysis`, {
    method: 'POST',
  });

  if (!response.ok) {
    throw new Error('Failed to initiate analysis');
  }

  return response.json();
};

export const getAnalysisResults = async (documentId: string) => {
  const response = await fetch(`${API_BASE_URL}/documents/${documentId}/analysis`, {
    method: 'GET',
  });

  if (!response.ok) {
    throw new Error('Failed to get analysis results');
  }

  return response.json();
};
