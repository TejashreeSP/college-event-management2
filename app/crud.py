from sqlalchemy.orm import Session
from sqlalchemy import func, select, desc
from . import models, schemas

def create_college(db: Session, data: schemas.CollegeCreate) -> models.College:
    obj = models.College(name=data.name, code=data.code)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def create_student(db: Session, data: schemas.StudentCreate) -> models.Student:
    obj = models.Student(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def create_event(db: Session, data: schemas.EventCreate) -> models.Event:
    obj = models.Event(**data.dict())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def register_student(db: Session, event_id: int, student_id: int):
    reg = models.Registration(event_id=event_id, student_id=student_id)
    db.add(reg); db.commit(); db.refresh(reg)
    return reg

def mark_attendance(db: Session, event_id: int, student_id: int, present: bool):
    from sqlalchemy.exc import IntegrityError
    try:
        att = models.Attendance(event_id=event_id, student_id=student_id, present=present)
        db.add(att); db.commit(); db.refresh(att)
        return att
    except Exception:
        # If record exists, update present
        att = db.query(models.Attendance).filter_by(event_id=event_id, student_id=student_id).one()
        att.present = present
        db.commit(); db.refresh(att)
        return att

def submit_feedback(db: Session, event_id: int, student_id: int, rating: int, comment: str | None):
    from sqlalchemy.exc import IntegrityError
    try:
        fb = models.Feedback(event_id=event_id, student_id=student_id, rating=rating, comment=comment)
        db.add(fb); db.commit(); db.refresh(fb)
        return fb
    except Exception:
        fb = db.query(models.Feedback).filter_by(event_id=event_id, student_id=student_id).one()
        fb.rating = rating; fb.comment = comment
        db.commit(); db.refresh(fb)
        return fb

# Reports
def event_popularity(db: Session, event_type: str | None = None):
    q = (
        db.query(models.Event.id, models.Event.title, models.Event.type, func.count(models.Registration.id).label("registrations"))
        .outerjoin(models.Registration, models.Registration.event_id == models.Event.id)
        .group_by(models.Event.id)
        .order_by(desc("registrations"))
    )
    if event_type:
        q = q.filter(models.Event.type == event_type)
    return [dict(id=i, title=t, type=ty, registrations=r) for (i, t, ty, r) in q.all()]

def event_attendance_summary(db: Session, event_id: int):
    total_regs = db.query(func.count(models.Registration.id)).filter_by(event_id=event_id).scalar()
    present = db.query(func.count(models.Attendance.id)).filter_by(event_id=event_id, present=True).scalar()
    absent = max(total_regs - present, 0) if total_regs else 0
    pct = (present / total_regs * 100.0) if total_regs else 0.0
    avg_rating = db.query(func.avg(models.Feedback.rating)).filter_by(event_id=event_id).scalar()
    return {
        "event_id": event_id,
        "registrations": int(total_regs or 0),
        "present": int(present or 0),
        "absent": int(absent or 0),
        "attendance_pct": round(pct, 2),
        "avg_feedback": round(float(avg_rating), 2) if avg_rating is not None else None,
    }

def student_participation(db: Session, student_id: int):
    attended = db.query(func.count(models.Attendance.id)).filter_by(student_id=student_id, present=True).scalar()
    registered = db.query(func.count(models.Registration.id)).filter_by(student_id=student_id).scalar()
    return {
        "student_id": student_id,
        "registered_events": int(registered or 0),
        "attended_events": int(attended or 0),
    }

def top_active_students(db: Session, limit: int = 3):
    q = (
        db.query(models.Student.id, models.Student.name, models.Student.college_id, func.count(models.Attendance.id).label("attended"))
        .join(models.Attendance, models.Attendance.student_id == models.Student.id)
        .filter(models.Attendance.present == True)
        .group_by(models.Student.id)
        .order_by(desc("attended"))
        .limit(limit)
    )
    return [dict(student_id=i, name=n, college_id=cid, attended=a) for (i, n, cid, a) in q.all()]
