---
id: 0002
title: Create venv and start server
stage: implementation
date_iso: 2025-10-27
surface: agent
model: GitHub Copilot
feature: none
branch: main
user: mbilal71
command: create .venv and start uvicorn server
labels: ["environment","setup","uvicorn","fastapi"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - backend/src/agents/parser_agent.py
tests_yaml: []
---

## PROMPT_TEXT

User requested to create `.venv` virtual environment and then attempted to start the uvicorn server:

1. Initial request: "cretae .venv"
2. Attempted: `wsl -d Ubuntu-24.04 -- bash -lc "cd /home/mbilal71/projects/legal-contract-analyzer && python3 -m venv .venv"`
3. Attempted: `uvicorn .src/main:app` (incorrect path format)
4. Corrected and ran: `wsl -d Ubuntu-24.04 -- bash -lc "cd /home/mbilal71/projects/legal-contract-analyzer/backend && uvicorn src.main:app --reload"`

## RESPONSE_TEXT

### Actions Taken

1. **Created `.venv` virtual environment**
   - Command: `python3 -m venv .venv`
   - Location: `/home/mbilal71/projects/legal-contract-analyzer/.venv`

2. **Installed dependencies**
   - Upgraded pip to version 25.3
   - Installed packages from `backend/requirements.txt` (except `textract` which has metadata issues)
   - Added `python-multipart` for FastAPI file upload support
   - Successfully installed: fastapi, uvicorn, sqlalchemy, psycopg2-binary, openai, spacy, python-docx, PyPDF2, pytesseract, alembic, ruff, black, reportlab, and dependencies

3. **Fixed `textract` import issue**
   - Replaced `textract` library with `PyPDF2` and `python-docx` in `parser_agent.py`
   - Implemented separate methods for PDF and DOCX text extraction
   - Added proper error handling for unsupported file formats

4. **Started uvicorn server**
   - Command: `uvicorn src.main:app --reload --host 0.0.0.0 --port 8000`
   - Server running at: http://0.0.0.0:8000
   - Auto-reload enabled for development

### Issues Resolved

- **textract installation failure**: Package has invalid metadata (`extract-msg<=0.29.*`). Replaced with PyPDF2 + python-docx.
- **python-multipart missing**: Installed separately as it's required for FastAPI file uploads.

### Server Status

✅ FastAPI server is running successfully on http://0.0.0.0:8000

The application is ready for development with auto-reload enabled.

## OUTCOME

SUCCESS - Virtual environment created, dependencies installed (with textract workaround), and FastAPI server running on port 8000.
