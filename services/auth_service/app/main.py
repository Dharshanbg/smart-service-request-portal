from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from .security import create_token, verify_token

app = FastAPI(title="Auth Service")
bearer = HTTPBearer(auto_error=True)

class LoginIn(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(body: LoginIn):
    if body.username == "admin" and body.password == "admin":
        token = create_token({"sub": body.username, "role": "admin"})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/verify")
def verify(creds: HTTPAuthorizationCredentials = Depends(bearer)):
    try:
        payload = verify_token(creds.credentials)
        return {"ok": True, "payload": payload}
    except ValueError:
        raise HTTPException(status_code=401, detail="Invalid token")
