# Quickstart: Legal Contract Analyzer

**Date**: 2025-10-27

This document provides instructions on how to set up and run the Legal Contract Analyzer project.

## Prerequisites

- Docker
- Docker Compose

## Setup

1.  **Clone the repository**:

    ```bash
    git clone <repository-url>
    cd legal-contract-analyzer
    ```

2.  **Build and run the Docker containers**:

    ```bash
    docker-compose up --build
    ```

## Usage

1.  **Upload a contract**:

    Send a `POST` request to `http://localhost:8000/contracts` with a `multipart/form-data` payload containing the contract file.

    **Example using `curl`**:

    ```bash
    curl -X POST -F "file=@/path/to/your/contract.pdf" http://localhost:8000/contracts
    ```

2.  **Check the analysis status**:

    Send a `GET` request to `http://localhost:8000/contracts/{contract_id}` to get the analysis results.

3.  **Download the report**:

    Send a `GET` request to `http://localhost:8000/contracts/{contract_id}/report` to download the summary report in PDF format.
