from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from database import get_db
from models import Vote, Candidate, Voter
from schemas.vote import VoteCreate, VoteRead
from auth import get_current_user  # JWT

router = APIRouter(
    prefix="/votes",
    tags=["Votes"]
)

@router.post("/", response_model=VoteRead)
def create_vote(vote: VoteCreate, db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    voter = db.query(Voter).filter(Voter.id == vote.voter_id).first()
    if not voter:
        raise HTTPException(status_code=404, detail="Voter not found")

    candidate = db.query(Candidate).filter(Candidate.id == vote.candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")

    existing_vote = db.query(Vote).filter(Vote.voter_id == vote.voter_id).first()
    if existing_vote:
        raise HTTPException(status_code=400, detail="Voter has already voted")

    db_vote = Vote(**vote.model_dump())
    db.add(db_vote)
    db.commit()
    db.refresh(db_vote)
    return db_vote

@router.get("/", response_model=List[VoteRead])
def list_votes(db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    return db.query(Vote).all()

@router.get("/statistics")
def vote_statistics(db: Session = Depends(get_db), user: dict = Depends(get_current_user)):
    total_votes = db.query(func.count(Vote.id)).scalar()
    total_voters_voted = db.query(func.count(Vote.voter_id.distinct())).scalar()

    votes_per_candidate = (
        db.query(Candidate.name, func.count(Vote.id).label("votes"))
        .join(Vote, Candidate.id == Vote.candidate_id, isouter=True)
        .group_by(Candidate.name)
        .all()
    )

    stats = []
    for candidate_name, votes in votes_per_candidate:
        percentage = (votes / total_votes * 100) if total_votes > 0 else 0
        stats.append({
            "candidate": candidate_name,
            "votes": votes,
            "percentage": round(percentage, 2)
        })

    return {
        "total_votes": total_votes,
        "total_voters_voted": total_voters_voted,
        "votes_per_candidate": stats
    }
