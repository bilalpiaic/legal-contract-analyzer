import { initiateAnalysis as apiInitiateAnalysis, getAnalysisResults as apiGetAnalysisResults } from './api';

export const initiateAnalysis = async (documentId: string) => {
  // Add any analysis-specific logic here before calling the API
  return apiInitiateAnalysis(documentId);
};

export const getAnalysisResults = async (documentId: string) => {
  // Add any analysis-specific logic here before calling the API
  return apiGetAnalysisResults(documentId);
};
