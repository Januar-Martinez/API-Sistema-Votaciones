from pydantic import BaseModel

class VoteBase(BaseModel):
    voter_id: int
    candidate_id: int

class VoteCreate(VoteBase):
    pass

class VoteRead(VoteBase):
    id: int

    class Config:
        orm_mode = True
