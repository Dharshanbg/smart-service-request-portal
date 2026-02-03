from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Optional, List
from .db import SessionLocal, engine, Base
from .models import ServiceRequest
from .schemas import RequestCreate, RequestOut, StatusUpdate
from .auth_client import verify_token_or_raise
from .notification_client import notify_status_change

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Request Service")
bearer = HTTPBearer(auto_error=True)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

async def require_auth(creds: HTTPAuthorizationCredentials = Depends(bearer)):
    try:
        await verify_token_or_raise(creds.credentials)
    except PermissionError:
        raise HTTPException(status_code=401, detail="Unauthorized")

def validate_transition(old: str, new: str) -> bool:
    allowed = {
        "Open": {"In Progress"},
        "In Progress": {"Resolved"},
        "Resolved": set()
    }
    return new in allowed.get(old, set())

@app.post("/requests", response_model=RequestOut, dependencies=[Depends(require_auth)])
async def create_request(body: RequestCreate, db: Session = Depends(get_db)):
    req = ServiceRequest(
        title=body.title,
        category=body.category,
        description=body.description,
        priority=body.priority,
        status="Open",
        requester_name=body.requester_name,
        requester_email=str(body.requester_email),
    )
    db.add(req)
    db.commit()
    db.refresh(req)
    return req

@app.get("/requests", response_model=List[RequestOut], dependencies=[Depends(require_auth)])
async def list_requests(
    category: Optional[str] = Query(default=None),
    status: Optional[str] = Query(default=None),
    priority: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    q = db.query(ServiceRequest)
    if category:
        q = q.filter(ServiceRequest.category == category)
    if status:
        q = q.filter(ServiceRequest.status == status)
    if priority:
        q = q.filter(ServiceRequest.priority == priority)
    return q.order_by(ServiceRequest.created_at.desc()).all()

@app.patch("/requests/{request_id}/status", response_model=RequestOut, dependencies=[Depends(require_auth)])
async def update_status(request_id: int, body: StatusUpdate, db: Session = Depends(get_db)):
    req = db.query(ServiceRequest).filter(ServiceRequest.id == request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")

    if not validate_transition(req.status, body.status):
        raise HTTPException(status_code=400, detail=f"Invalid transition: {req.status} -> {body.status}")

    req.status = body.status
    db.commit()
    db.refresh(req)

    await notify_status_change(req.requester_email, req.id, req.status)
    return req
