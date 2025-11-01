from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    ForeignKey,
    UniqueConstraint
)
from sqlalchemy.orm import relationship

from database import Base

class Voter(Base):
    __tablename__ = "voters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True, index=True)
    has_voted = Column(Boolean, default=False)

    votes = relationship("Vote", back_populates="voter")

    def __repr__(self):
        return f"<Voter(id={self.id}, name={self.name}, email={self.email})>"


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    party = Column(String, nullable=True)
    votes = Column(Integer, default=0)

    votes_received = relationship("Vote", back_populates="candidate")

    def __repr__(self):
        return f"<Candidate(id={self.id}, name={self.name}, party={self.party})>"


class Vote(Base):
    __tablename__ = "votes"

    id = Column(Integer, primary_key=True, index=True)

    voter_id = Column(Integer, ForeignKey("voters.id"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=False)

    voter = relationship("Voter", back_populates="votes")
    candidate = relationship("Candidate", back_populates="votes_received")

    __table_args__ = (
        UniqueConstraint("voter_id", name="unique_voter_vote"),
    )

    def __repr__(self):
        return f"<Vote(id={self.id}, voter_id={self.voter_id}, candidate_id={self.candidate_id})>"
