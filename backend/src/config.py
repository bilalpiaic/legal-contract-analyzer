from pydantic_settings import BaseSettings
from typing import Optional
from pathlib import Path

class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env file"""
    
    # Database configuration
    # Default: SQLite in backend directory
    # Production: Set DATABASE_URL env var to PostgreSQL connection string
    # Example: postgresql://user:password@localhost:5432/dbname
    database_url: str = "sqlite:///./legal_contracts.db"
    
    # OpenAI API configuration
    openai_api_key: Optional[str] = None
    openai_model: str = "gpt-4"  # Default model for analysis
    
    # Application settings
    app_name: str = "Legal Contract Analyzer"
    debug: bool = False
    
    # File upload settings
    max_upload_size: int = 10 * 1024 * 1024  # 10MB in bytes
    allowed_extensions: list[str] = [".pdf", ".docx", ".doc"]
    
    # Temporary file storage
    temp_dir: Path = Path("/tmp")

    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'
        case_sensitive = False

settings = Settings()
