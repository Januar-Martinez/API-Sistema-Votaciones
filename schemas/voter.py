from pydantic import BaseModel, EmailStr

class VoterBase(BaseModel):
    name: str
    email: EmailStr

class VoterCreate(VoterBase):
    pass

class VoterRead(VoterBase):
    id: int

    class Config:
        orm_mode = True