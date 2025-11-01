from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordRequestForm
from auth import login_for_access_token, get_current_user
from database import get_db
from routers import voters, candidates, votes

app = FastAPI()

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db=Depends(get_db)):
    return login_for_access_token(form_data, db)

@app.get("/me")
def read_me(current_user = Depends(get_current_user)):
    return current_user

app.include_router(voters.router)
app.include_router(candidates.router)
app.include_router(votes.router)

@app.get("/")
def root():
    return {"status": "ok"}
