from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Campus Event Reporting System", version="0.1.0")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def health():
    return {"ok": True}

@app.post("/colleges", response_model=schemas.CollegeOut)
def create_college(data: schemas.CollegeCreate, db: Session = Depends(get_db)):
    return crud.create_college(db, data)

@app.post("/students", response_model=schemas.StudentOut)
def create_student(data: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, data)

@app.post("/events", response_model=schemas.EventOut)
def create_event(data: schemas.EventCreate, db: Session = Depends(get_db)):
    return crud.create_event(db, data)

@app.post("/events/{event_id}/register")
def register_student(event_id: int, data: schemas.RegisterIn, db: Session = Depends(get_db)):
    try:
        reg = crud.register_student(db, event_id, data.student_id)
        return {"status": "registered", "registration_id": reg.id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/events/{event_id}/attendance")
def mark_attendance(event_id: int, data: schemas.AttendanceIn, db: Session = Depends(get_db)):
    try:
        att = crud.mark_attendance(db, event_id, data.student_id, data.present)
        return {"status": "ok", "attendance_id": att.id, "present": att.present}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/events/{event_id}/feedback")
def submit_feedback(event_id: int, data: schemas.FeedbackIn, db: Session = Depends(get_db)):
    try:
        fb = crud.submit_feedback(db, event_id, data.student_id, data.rating, data.comment)
        return {"status": "ok", "feedback_id": fb.id, "rating": fb.rating}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Reports
@app.get("/reports/events/popularity")
def popularity(event_type: str | None = None, db: Session = Depends(get_db)):
    return crud.event_popularity(db, event_type)

@app.get("/reports/events/{event_id}/attendance")
def event_attendance(event_id: int, db: Session = Depends(get_db)):
    return crud.event_attendance_summary(db, event_id)

@app.get("/reports/students/participation")
def participation(student_id: int, db: Session = Depends(get_db)):
    return crud.student_participation(db, student_id)

@app.get("/reports/students/top")
def top_students(limit: int = 3, db: Session = Depends(get_db)):
    return crud.top_active_students(db, limit)
