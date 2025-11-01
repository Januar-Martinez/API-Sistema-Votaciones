from pydantic import BaseModel

class CandidateBase(BaseModel):
    name: str
    party: str

class CandidateCreate(CandidateBase):
    pass

class CandidateRead(CandidateBase):
    id: int

    class Config:
        orm_mode = True
