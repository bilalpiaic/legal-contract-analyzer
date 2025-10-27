import { uploadDocument, initiateAnalysis, getAnalysisResults } from './api';

describe('API Service', () => {
  beforeEach(() => {
    global.fetch = jest.fn();
  });

  afterEach(() => {
    jest.restoreAllMocks();
  });

  it('uploadDocument should call the correct endpoint', async () => {
    const mockFile = new File(['content'], 'test.pdf', { type: 'application/pdf' });
    (global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({ id: '123' }),
    });

    await uploadDocument(mockFile);
    expect(global.fetch).toHaveBeenCalledWith(
      expect.stringContaining('/documents'),
      expect.objectContaining({
        method: 'POST',
        body: expect.any(FormData),
      })
    );
  });

  it('initiateAnalysis should call the correct endpoint', async () => {
    (global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({ status: 'initiated' }),
    });

    await initiateAnalysis('doc-123');
    expect(global.fetch).toHaveBeenCalledWith(
      expect.stringContaining('/documents/doc-123/analysis'),
      expect.objectContaining({
        method: 'POST',
      })
    );
  });

  it('getAnalysisResults should call the correct endpoint', async () => {
    (global.fetch as jest.Mock).mockResolvedValueOnce({
      ok: true,
      json: () => Promise.resolve({ results: {} }),
    });

    await getAnalysisResults('doc-123');
    expect(global.fetch).toHaveBeenCalledWith(
      expect.stringContaining('/documents/doc-123/analysis'),
      expect.objectContaining({
        method: 'GET',
      })
    );
  });
});
