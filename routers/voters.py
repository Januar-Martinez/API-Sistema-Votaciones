from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from models import Voter
from schemas.voter import VoterCreate, VoterRead
from auth import get_current_user  # JWT

router = APIRouter(
    prefix="/voters",
    tags=["Voters"]
)

@router.post("/", response_model=VoterRead)
def create_voter(voter: VoterCreate, db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    db_voter = Voter(**voter.model_dump())
    db.add(db_voter)
    db.commit()
    db.refresh(db_voter)
    return db_voter

@router.get("/", response_model=List[VoterRead])
def list_voters(
    name: Optional[str] = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    query = db.query(Voter)
    if name:
        query = query.filter(Voter.name.ilike(f"%{name}%"))
    return query.offset(skip).limit(limit).all()

@router.get("/{voter_id}", response_model=VoterRead)
def get_voter(voter_id: int, db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    voter = db.query(Voter).filter(Voter.id == voter_id).first()
    if not voter:
        raise HTTPException(status_code=404, detail="Voter not found")
    return voter

@router.delete("/{voter_id}", response_model=dict)
def delete_voter(voter_id: int, db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    voter = db.query(Voter).filter(Voter.id == voter_id).first()
    if not voter:
        raise HTTPException(status_code=404, detail="Voter not found")
    db.delete(voter)
    db.commit()
    return {"message": f"Voter {voter_id} deleted successfully"}
