from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from .db import SessionLocal, engine, Base
from .models import Notification
from .schemas import NotifyIn, NotifyOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Notification Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/notify", response_model=NotifyOut)
def notify(body: NotifyIn, db: Session = Depends(get_db)):
    n = Notification(email=str(body.email), request_id=body.request_id, message=body.message)
    db.add(n)
    db.commit()
    db.refresh(n)
    return n

@app.get("/notifications", response_model=List[NotifyOut])
def list_notifications(email: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(Notification)
    if email:
        q = q.filter(Notification.email == email)
    return q.order_by(Notification.created_at.desc()).all()
