# Data Model: User-Friendly Frontend

**Date**: 2025-10-27

This document outlines the data model for the User-Friendly Frontend feature.

## Entities

### Document

Represents a legal document uploaded by the user.

**Attributes**:

-   `id`: `string` (unique identifier)
-   `name`: `string` (file name)
-   `type`: `string` (file type, e.g., "pdf", "docx", "txt")
-   `size`: `number` (file size in bytes)
-   `uploadedAt`: `Date` (timestamp of when the document was uploaded)

### Analysis

Represents the results of a document analysis.

**Attributes**:

-   `id`: `string` (unique identifier)
-   `documentId`: `string` (foreign key to the Document entity)
-   `status`: `string` (e.g., "pending", "in-progress", "completed", "failed")
-   `results`: `object` (the analysis results, including key terms, potential issues, and unusual clauses)
-   `createdAt`: `Date` (timestamp of when the analysis was created)
-   `completedAt`: `Date` (timestamp of when the analysis was completed)
