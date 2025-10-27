from fastapi import BackgroundTasks
from sqlalchemy.orm import Session
from uuid import UUID
from .. import models
from ..agents.parser_agent import ParserAgent
from ..agents.analyzer_agent import AnalyzerAgent
from ..agents.risk_agent import RiskAgent

class ContractService:
    def __init__(self, db: Session):
        self.db = db

    def process_contract(self, contract_id: str, background_tasks: BackgroundTasks):
        """Queue contract processing as a background task"""
        background_tasks.add_task(self._process, contract_id)

    def _process(self, contract_id: str):
        """
        Process contract: extract text, analyze, and store results.
        Runs in background to avoid blocking the upload response.
        """
        # Convert string to UUID for database query
        try:
            contract_uuid = UUID(contract_id)
        except ValueError:
            print(f"Invalid UUID: {contract_id}")
            return
        
        contract = self.db.query(models.Contract).filter(models.Contract.id == contract_uuid).first()
        if not contract:
            print(f"Contract not found: {contract_id}")
            return

        # Save the file temporarily for processing
        temp_path = f"/tmp/{contract.file_name}"
        with open(temp_path, "wb") as f:
            f.write(contract.file_content)

        parser = ParserAgent()
        try:
            # Extract text from document
            text = parser.extract_text(temp_path)
            
            # Analyze with NLP
            analyzer = AnalyzerAgent()
            key_terms = analyzer.extract_key_terms(text)
            for term in key_terms:
                db_term = models.KeyTerm(
                    contract_id=contract.id,
                    term_type=term["term_type"],
                    value=term["value"],
                    location_start=term["location_start"],
                    location_end=term["location_end"],
                )
                self.db.add(db_term)

            # Identify risks
            risk_agent = RiskAgent()
            unusual_clauses = risk_agent.identify_unusual_clauses(text)
            for clause in unusual_clauses:
                db_clause = models.UnusualClause(
                    contract_id=contract.id,
                    clause_text=clause["clause_text"],
                    deviation_score=clause["deviation_score"],
                    explanation=clause["explanation"],
                )
                self.db.add(db_clause)

            potential_issues = risk_agent.identify_potential_issues(text)
            for issue in potential_issues:
                db_issue = models.PotentialIssue(
                    contract_id=contract.id,
                    issue_type=issue["issue_type"],
                    description=issue["description"],
                    severity_level=issue["severity_level"],
                )
                self.db.add(db_issue)

            contract.status = "analyzed"
            print(f"✓ Contract {contract_id} analyzed successfully")
            
        except Exception as e:
            contract.status = "failed"
            print(f"✗ Contract {contract_id} analysis failed: {str(e)}")
        
        self.db.commit()
