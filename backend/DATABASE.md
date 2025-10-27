# Database Setup

## Overview

The application uses **SQLite** by default for development and can be configured to use **PostgreSQL** for production.

## Database Configuration

### SQLite (Default - Development)

The default configuration uses SQLite, which stores data in a local file:
- **File location**: `backend/legal_contracts.db`
- **Connection string**: `sqlite:///./legal_contracts.db`

**Advantages**:
- No installation required
- Perfect for development and testing
- Portable (single file)
- Zero configuration

### PostgreSQL (Production)

For production deployments, use PostgreSQL:

1. Install PostgreSQL
2. Create a database:
   ```sql
   CREATE DATABASE legal_contracts;
   ```

3. Update `.env` file:
   ```env
   DATABASE_URL=postgresql://username:password@localhost:5432/legal_contracts
   ```

## Database Initialization

### Automatic Initialization

The database tables are automatically created on application startup. Just run:

```bash
uvicorn src.main:app --reload
```

The app will:
1. Load the database URL from `.env`
2. Create all necessary tables if they don't exist
3. Print: `✓ Database tables initialized`

### Manual Initialization

You can also initialize the database manually:

```bash
# From backend directory
python -m src.db_init
```

## Database Migrations (Alembic)

For schema changes and version control, use Alembic:

### Create a Migration

```bash
# From project root
alembic revision --autogenerate -m "Description of changes"
```

### Apply Migrations

```bash
# Apply all pending migrations
alembic upgrade head

# Downgrade one version
alembic downgrade -1

# View migration history
alembic history
```

### Migration Files

Migrations are stored in `backend/alembic/versions/`

## Database Schema

### Tables

1. **contracts**
   - `id` (UUID, primary key)
   - `file_name` (string)
   - `file_content` (binary)
   - `format` (string: pdf, docx)
   - `status` (string: pending, analyzed, failed)
   - `created_at` (timestamp)
   - `updated_at` (timestamp)

2. **key_terms**
   - `id` (UUID)
   - `contract_id` (UUID, foreign key)
   - `term_type` (string)
   - `value` (string)
   - `location_start` (integer)
   - `location_end` (integer)

3. **unusual_clauses**
   - `id` (UUID)
   - `contract_id` (UUID, foreign key)
   - `clause_text` (string)
   - `deviation_score` (float)
   - `explanation` (string)

4. **potential_issues**
   - `id` (UUID)
   - `contract_id` (UUID, foreign key)
   - `issue_type` (string)
   - `description` (string)
   - `severity_level` (string)

## Switching Databases

### From SQLite to PostgreSQL

1. Install PostgreSQL and create database
2. Update `DATABASE_URL` in `.env`
3. Run migrations:
   ```bash
   alembic upgrade head
   ```

### From PostgreSQL to SQLite

1. Update `DATABASE_URL` in `.env` to:
   ```
   DATABASE_URL=sqlite:///./legal_contracts.db
   ```
2. Run migrations:
   ```bash
   alembic upgrade head
   ```

**Note**: Existing data won't transfer automatically. Use database export/import tools if you need to migrate data.

## Database Tools

### View SQLite Database

```bash
# Open SQLite CLI
sqlite3 legal_contracts.db

# List tables
.tables

# View schema
.schema contracts

# Query data
SELECT * FROM contracts;

# Exit
.quit
```

### Database Admin Tools

- **SQLite**: [DB Browser for SQLite](https://sqlitebrowser.org/)
- **PostgreSQL**: [pgAdmin](https://www.pgadmin.org/)

## Troubleshooting

### Tables not created

```bash
# Reinitialize database
python -m src.db_init
```

### Migration conflicts

```bash
# Check current version
alembic current

# Stamp database with specific version
alembic stamp head
```

### Reset database (⚠️ Deletes all data)

```bash
# Delete the database file
rm legal_contracts.db

# Or use reset script (in Python)
python -c "from src.db_init import reset_db; reset_db()"
```
