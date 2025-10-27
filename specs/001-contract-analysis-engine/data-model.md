# Data Model: Legal Contract Analyzer

**Date**: 2025-10-27

This document describes the data model for the Legal Contract Analyzer, based on the key entities identified in the feature specification.

## Tables

### `contracts`

Stores information about the uploaded contract documents.

| Column | Type | Description |
|---|---|---|
| `id` | `UUID` | Primary key. |
| `file_name` | `VARCHAR(255)` | The original name of the uploaded file. |
| `file_content` | `BYTEA` | The binary content of the uploaded file. |
| `format` | `VARCHAR(10)` | The format of the file (e.g., "pdf", "docx"). |
| `status` | `VARCHAR(20)` | The processing status of the contract (e.g., "pending", "processing", "analyzed", "failed"). |
| `created_at` | `TIMESTAMP` | The timestamp when the contract was uploaded. |
| `updated_at` | `TIMESTAMP` | The timestamp when the contract was last updated. |

### `key_terms`

Stores the key terms extracted from the contracts.

| Column | Type | Description |
|---|---|---|
| `id` | `UUID` | Primary key. |
| `contract_id` | `UUID` | Foreign key to the `contracts` table. |
| `term_type` | `VARCHAR(50)` | The type of the key term (e.g., "party", "date", "amount"). |
| `value` | `TEXT` | The extracted value of the key term. |
| `location_start` | `INTEGER` | The starting position of the term in the original document. |
| `location_end` | `INTEGER` | The ending position of the term in the original document. |

### `unusual_clauses`

Stores the unusual clauses identified in the contracts.

| Column | Type | Description |
|---|---|---|
| `id` | `UUID` | Primary key. |
| `contract_id` | `UUID` | Foreign key to the `contracts` table. |
| `clause_text` | `TEXT` | The text of the unusual clause. |
| `deviation_score` | `FLOAT` | A score representing how much the clause deviates from the norm. |
| `explanation` | `TEXT` | An explanation of why the clause is considered unusual. |

### `potential_issues`

Stores the potential legal issues flagged in the contracts.

| Column | Type | Description |
|---|---|---|
| `id` | `UUID` | Primary key. |
| `contract_id` | `UUID` | Foreign key to the `contracts` table. |
| `issue_type` | `VARCHAR(100)` | The type of the potential issue. |
| `description` | `TEXT` | A description of the potential issue. |
| `severity_level` | `VARCHAR(20)` | The severity level of the issue (e.g., "low", "medium", "high"). |
