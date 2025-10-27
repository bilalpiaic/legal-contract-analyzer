from fastapi import APIRouter, UploadFile, File, Depends, BackgroundTasks, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from uuid import UUID
from .. import crud
from ..database import SessionLocal
from ..services.contract_service import ContractService
from ..services.report_service import ReportService

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/contracts")
async def upload_contract(background_tasks: BackgroundTasks, file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Upload a contract file (PDF or DOCX) for analysis.
    Returns the contract ID for tracking.
    """
    contract = crud.create_contract(db=db, file=file)
    contract_service = ContractService(db=db)
    contract_service.process_contract(contract_id=str(contract.id), background_tasks=background_tasks)
    return {"contract_id": str(contract.id)}

@router.get("/contracts/{contract_id}")
def get_analysis_results(contract_id: UUID, db: Session = Depends(get_db)):
    """
    Get the analysis results for a contract.
    Returns key terms, unusual clauses, and potential issues.
    """
    analysis = crud.get_contract_analysis(db=db, contract_id=contract_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Contract not found")
    return analysis

@router.get("/contracts/{contract_id}/report")
def download_summary_report(contract_id: UUID, db: Session = Depends(get_db)):
    """
    Download a PDF report of the contract analysis.
    """
    analysis = crud.get_contract_analysis(db=db, contract_id=contract_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="Contract not found")
    report_service = ReportService()
    pdf_content = report_service.generate_report(analysis)
    return StreamingResponse(iter([pdf_content]), media_type="application/pdf")
