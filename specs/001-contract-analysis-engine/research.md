# Research: Legal Contract Analyzer

**Date**: 2025-10-27

## 1. PDF/DOCX Text Extraction

**Decision**: Use the `textract` library.

**Rationale**: `textract` provides a simple, unified interface for extracting text from multiple file types, including PDF and DOCX. It handles many edge cases automatically and is well-maintained.

**Alternatives considered**:

- `PyPDF2`: Good for PDFs, but requires a separate library for DOCX.
- `python-docx`: Good for DOCX, but requires a separate library for PDFs.

## 2. Optical Character Recognition (OCR)

**Decision**: Use the `pytesseract` library, a Python wrapper for Google's Tesseract-OCR engine.

**Rationale**: Tesseract is a powerful and mature OCR engine. `pytesseract` is a simple and effective way to use it from Python. It is well-documented and has a large user community.

**Alternatives considered**:

- `easyocr`: Simpler to set up, but may be less accurate for complex documents.

## 3. OpenAI Agents SDK with FastAPI

**Decision**: Use FastAPI's `BackgroundTasks` for long-running agent processes.

**Rationale**: `BackgroundTasks` allows us to offload the contract analysis to a background process, preventing the API from blocking. The agent's state can be stored in the PostgreSQL database, and the client can poll for status updates.

**Alternatives considered**:

- **Celery**: A more powerful but also more complex solution for managing background tasks. For the initial version, `BackgroundTasks` is sufficient.

## 4. Named Entity Recognition (NER) with Spacy

**Decision**: Start with Spacy's built-in `en_core_web_lg` model and fine-tune it with a custom dataset of legal contracts.

**Rationale**: The `en_core_web_lg` model provides a good baseline for NER. Fine-tuning it on a custom dataset of legal documents will significantly improve its accuracy for identifying legal-specific entities.

**Alternatives considered**:

- **Training a model from scratch**: This would be very time-consuming and require a large amount of labeled data.
- **Using a pre-trained legal NER model**: There are some pre-trained models available, but they may not be suitable for our specific use case. Fine-tuning our own model gives us more control and better performance.
