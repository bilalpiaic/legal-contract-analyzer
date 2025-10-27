from sqlalchemy.orm import Session
from fastapi import UploadFile
from uuid import UUID
from . import models

def create_contract(db: Session, file: UploadFile):
    """Create a new contract record from uploaded file"""
    db_contract = models.Contract(
        file_name=file.filename,
        file_content=file.file.read(),
        format=file.filename.split(".")[-1],
    )
    db.add(db_contract)
    db.commit()
    db.refresh(db_contract)
    return db_contract

def get_contract_analysis(db: Session, contract_id: UUID):
    """Get contract and all related analysis data"""
    # Query contract by UUID
    contract = db.query(models.Contract).filter(models.Contract.id == contract_id).first()
    if not contract:
        return None
    
    # Get all related data
    key_terms = db.query(models.KeyTerm).filter(models.KeyTerm.contract_id == contract_id).all()
    unusual_clauses = db.query(models.UnusualClause).filter(models.UnusualClause.contract_id == contract_id).all()
    potential_issues = db.query(models.PotentialIssue).filter(models.PotentialIssue.contract_id == contract_id).all()
    
    return {
        "id": str(contract.id),
        "file_name": contract.file_name,
        "format": contract.format,
        "status": contract.status,
        "created_at": contract.created_at.isoformat() if contract.created_at else None,
        "updated_at": contract.updated_at.isoformat() if contract.updated_at else None,
        "key_terms": [
            {
                "id": str(term.id),
                "term_type": term.term_type,
                "value": term.value,
                "location_start": term.location_start,
                "location_end": term.location_end,
            }
            for term in key_terms
        ],
        "unusual_clauses": [
            {
                "id": str(clause.id),
                "clause_text": clause.clause_text,
                "deviation_score": clause.deviation_score,
                "explanation": clause.explanation,
            }
            for clause in unusual_clauses
        ],
        "potential_issues": [
            {
                "id": str(issue.id),
                "issue_type": issue.issue_type,
                "description": issue.description,
                "severity_level": issue.severity_level,
            }
            for issue in potential_issues
        ],
    }
