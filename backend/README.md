# Legal Contract Analyzer - Setup Guide

## Quick Start

### 1. Prerequisites
- Python 3.11 or higher
- pip and venv

### 2. Installation

```bash
# Clone repository and navigate to project root
cd legal-contract-analyzer

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
# On Linux/WSL:
source .venv/bin/activate
# On Windows PowerShell:
.venv\Scripts\Activate.ps1

# Install dependencies
pip install --upgrade pip
pip install -r backend/requirements.txt

# Download spaCy English model (required for NLP)
python -m spacy download en_core_web_lg
```

### 3. Configuration

Create or edit `backend/.env`:

```env
# Database (SQLite by default)
DATABASE_URL=sqlite:///./legal_contracts.db

# OpenAI API Key (required for AI analysis)
OPENAI_API_KEY=your-api-key-here
OPENAI_MODEL=gpt-4

# Application
DEBUG=false
APP_NAME=Legal Contract Analyzer
```

### 4. Initialize Database

```bash
# From project root
cd backend

# Option 1: Auto-initialize (runs on first startup)
uvicorn src.main:app --reload

# Option 2: Manual initialize
python -m src.db_init
```

### 5. Run Development Server

```bash
# From backend directory
uvicorn src.main:app --reload --host localhost --port 8000
```

Server will start at: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Alternative Docs: http://localhost:8000/redoc

## Database Options

### SQLite (Default - Recommended for Development)

**Configured by default.** Database file created automatically at `backend/legal_contracts.db`.

**Advantages:**
- Zero configuration
- No installation required  
- Perfect for development
- Portable (single file)

### PostgreSQL (Production)

For production deployments:

1. **Install PostgreSQL**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install postgresql postgresql-contrib
   
   # macOS
   brew install postgresql
   ```

2. **Create Database**
   ```bash
   sudo -u postgres psql
   CREATE DATABASE legal_contracts;
   CREATE USER dbuser WITH PASSWORD 'password';
   GRANT ALL PRIVILEGES ON DATABASE legal_contracts TO dbuser;
   \q
   ```

3. **Update .env**
   ```env
   DATABASE_URL=postgresql://dbuser:password@localhost:5432/legal_contracts
   ```

4. **Install PostgreSQL driver**
   ```bash
   pip install psycopg2-binary
   ```

5. **Run migrations**
   ```bash
   alembic upgrade head
   ```

## Database Migrations

```bash
# From project root
cd legal-contract-analyzer

# Create new migration after model changes
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head

# Rollback one version
alembic downgrade -1

# View history
alembic history
```

## API Endpoints

### Upload Contract
```bash
POST /contracts
Content-Type: multipart/form-data
Body: file (PDF or DOCX)

Response:
{
  "contract_id": "uuid"
}
```

### Get Analysis
```bash
GET /contracts/{contract_id}

Response:
{
  "id": "uuid",
  "status": "analyzed|pending|failed",
  "key_terms": [...],
  "unusual_clauses": [...],
  "potential_issues": [...]
}
```

### Download Report
```bash
GET /contracts/{contract_id}/report

Response: PDF file
```

## Testing

```bash
# From backend directory

# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/unit/test_agents.py
```

## Development

### Code Quality

```bash
# Format code
black src/

# Lint code
ruff src/

# Type checking (if using mypy)
mypy src/
```

### Hot Reload

The server automatically reloads when you save Python files (with `--reload` flag):

```bash
uvicorn src.main:app --reload
```

## Project Structure

```
backend/
├── src/
│   ├── main.py              # FastAPI app
│   ├── config.py            # Settings & configuration
│   ├── database.py          # Database setup
│   ├── db_init.py           # Database initialization
│   ├── crud.py              # Database operations
│   ├── models/              # SQLAlchemy models
│   │   ├── contract.py
│   │   ├── key_term.py
│   │   ├── unusual_clause.py
│   │   └── potential_issue.py
│   ├── api/                 # API routes
│   │   └── contracts.py
│   ├── agents/              # AI agents
│   │   ├── parser_agent.py
│   │   ├── analyzer_agent.py
│   │   └── risk_agent.py
│   ├── services/            # Business logic
│   │   ├── contract_service.py
│   │   └── report_service.py
│   └── middleware/          # HTTP middleware
├── alembic/                 # Database migrations
├── tests/                   # Test files
├── .env                     # Environment variables
├── requirements.txt         # Python dependencies
└── DATABASE.md             # Database documentation
```

## Troubleshooting

### Database Issues

**Tables not created:**
```bash
python -m src.db_init
```

**Reset database (⚠️ deletes all data):**
```bash
rm legal_contracts.db
python -m src.db_init
```

### Import Errors

**ModuleNotFoundError:**
```bash
# Make sure you're in the backend directory
cd backend
# And virtual environment is activated
source ../.venv/bin/activate  # Linux/WSL
```

### spaCy Model Not Found

```bash
python -m spacy download en_core_web_lg
```

### Port Already in Use

```bash
# Find and kill process
lsof -i :8000  # Linux/macOS
# Kill the process ID shown
kill -9 <PID>

# Or use different port
uvicorn src.main:app --reload --port 8001
```

## Production Deployment

### Environment Variables

```env
DATABASE_URL=postgresql://user:pass@db:5432/legal_contracts
OPENAI_API_KEY=sk-...
DEBUG=false
```

### Run with Gunicorn

```bash
pip install gunicorn
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Docker (Optional)

```bash
# Build image
docker build -t legal-contract-analyzer .

# Run container
docker run -p 8000:8000 --env-file .env legal-contract-analyzer
```

## Support

For issues or questions:
- Check DATABASE.md for database-specific help
- Review API docs at /docs endpoint
- Check logs for error messages
