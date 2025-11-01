from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from models import Candidate
from schemas.candidate import CandidateCreate, CandidateRead
from auth import get_current_user  # JWT

router = APIRouter(
    prefix="/candidates",
    tags=["Candidates"]
)

@router.post("/", response_model=CandidateRead)
def create_candidate(candidate: CandidateCreate, db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    db_candidate = Candidate(**candidate.model_dump())
    db.add(db_candidate)
    db.commit()
    db.refresh(db_candidate)
    return db_candidate

@router.get("/", response_model=List[CandidateRead])
def list_candidates(
    name: Optional[str] = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    query = db.query(Candidate)
    if name:
        query = query.filter(Candidate.name.ilike(f"%{name}%"))
    return query.offset(skip).limit(limit).all()

@router.get("/{candidate_id}", response_model=CandidateRead)
def get_candidate(candidate_id: int, db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate

@router.delete("/{candidate_id}", response_model=dict)
def delete_candidate(candidate_id: int, db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    candidate = db.query(Candidate).filter(Candidate.id == candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    db.delete(candidate)
    db.commit()
    return {"message": f"Candidate {candidate_id} deleted successfully"}
