import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import HomePage from '../../src/pages/index';
import UploadPage from '../../src/pages/upload';
import { uploadDocument } from '../../src/services/document';

// Mock the next/router
jest.mock('next/router', () => ({
  useRouter: () => ({
    push: jest.fn(),
  }),
}));

// Mock the uploadDocument service
jest.mock('../../src/services/document', () => ({
  uploadDocument: jest.fn(),
}));

describe('End-to-End User Flows', () => {
  it('should allow a user to upload a document and see it on the dashboard', async () => {
    (uploadDocument as jest.Mock).mockResolvedValueOnce({ id: 'new-doc', name: 'test.pdf' });

    render(<UploadPage />);

    // Simulate file selection
    const file = new File(['content'], 'test.pdf', { type: 'application/pdf' });
    const input = screen.getByRole('textbox', { name: /file/i }); // Corrected selector
    fireEvent.change(input, { target: { files: [file] } });

    // Simulate upload
    const uploadButton = screen.getByRole('button', { name: /upload/i });
    fireEvent.click(uploadButton);

    await waitFor(() => {
      expect(screen.getByText('Document uploaded successfully!')).toBeInTheDocument();
    });

    // Now, navigate to the home page (this part would typically be a separate test or a more complex setup)
    // For this integration test, we'll just render the HomePage to check if the document appears.
    // In a real scenario, the dashboard would fetch the actual list of documents.
    render(<HomePage />);
    expect(screen.getByText('test.pdf')).toBeInTheDocument();
  });
});