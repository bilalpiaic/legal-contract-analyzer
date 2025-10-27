# Tasks: Legal Contract Analyzer

**Input**: Design documents from `/specs/001-contract-analysis-engine/`

## Phase 1: Setup

- [x] T001 Create project structure per implementation plan in `plan.md`
- [x] T002 Initialize Python project with FastAPI and other dependencies in `backend/`
- [x] T003 [P] Configure linting and formatting tools (e.g., ruff, black) in `backend/`

## Phase 2: Foundational

- [x] T004 Setup database schema and migrations framework (e.g., Alembic) in `backend/`
- [x] T005 [P] Implement logging and error handling middleware in `backend/src/middleware/`
- [x] T006 [P] Setup environment configuration management in `backend/`

## Phase 3: User Story 1 - Upload and Parse Contract

**Goal**: Allow users to upload a contract and extract its text.
**Independent Test**: A user can upload a PDF or DOCX file and the system will save the file and extract the text content.

### Implementation for User Story 1

- [x] T007 [US1] Create `Contract` model in `backend/src/models/contract.py`
- [x] T008 [US1] Implement file upload endpoint (`POST /contracts`) in `backend/src/api/contracts.py`
- [x] T009 [US1] Implement `ParserAgent` to extract text from PDF/DOCX files using `textract` in `backend/src/agents/parser_agent.py`
- [x] T010 [US1] Implement background task to process uploaded contracts in `backend/src/services/contract_service.py`

## Phase 4: User Story 2 - Extract Key Terms

**Goal**: Extract key terms from the contract text.
**Independent Test**: After a contract is processed, the extracted key terms are saved to the database.

### Implementation for User Story 2

- [x] T011 [US2] Create `KeyTerm` model in `backend/src/models/key_term.py`
- [x] T012 [US2] Implement `AnalyzerAgent` to extract key terms using Spacy in `backend/src/agents/analyzer_agent.py`
- [x] T013 [US2] Update `ContractService` to call the `AnalyzerAgent` in `backend/src/services/contract_service.py`

## Phase 5: User Story 3 - Identify Unusual Clauses and Potential Issues

**Goal**: Identify unusual clauses and potential legal issues in the contract.
**Independent Test**: After a contract is processed, any identified unusual clauses and potential issues are saved to the database.

### Implementation for User Story 3

- [x] T014 [US3] Create `UnusualClause` and `PotentialIssue` models in `backend/src/models/`
- [x] T015 [US3] Implement `RiskAgent` to identify unusual clauses and potential issues in `backend/src/agents/risk_agent.py`
- [x] T016 [US3] Update `ContractService` to call the `RiskAgent` in `backend/src/services/contract_service.py`

## Phase 6: User Story 4 - Generate Summary Report

**Goal**: Generate a summary report of the contract analysis.
**Independent Test**: A user can download a PDF report summarizing the contract analysis.

### Implementation for User Story 4

- [x] T017 [US4] Implement endpoint to get analysis results (`GET /contracts/{contract_id}`) in `backend/src/api/contracts.py`
- [x] T018 [US4] Implement endpoint to download summary report (`GET /contracts/{contract_id}/report`) in `backend/src/api/contracts.py`
- [x] T019 [US4] Implement PDF generation for the summary report in `backend/src/services/report_service.py`

## Phase 7: Polish & Cross-Cutting Concerns

- [x] T020 [P] Add unit tests for all services and agents in `backend/tests/`
- [x] T021 [P] Add integration tests for the API endpoints in `backend/tests/`
- [x] T022 [P] Write documentation for the API in `docs/`
- [x] T023 [P] Review and improve error handling and logging
