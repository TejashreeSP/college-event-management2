# Seed script to populate sample data
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from .models import Base
from . import crud, schemas
from datetime import datetime, timedelta
import random

def run():
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()
    try:
        # Colleges
        ait = crud.create_college(db, schemas.CollegeCreate(name="Acharya Institute of Technology", code="AIT"))
        nhce = crud.create_college(db, schemas.CollegeCreate(name="New Horizon College of Engineering", code="NHCE"))

        # Students
        students = []
        for i in range(1, 21):
            college_id = ait.id if i <= 10 else nhce.id
            st = crud.create_student(db, schemas.StudentCreate(
                college_id=college_id,
                roll_no=f"{2021 + (i%4)}AI{str(i).zfill(3)}",
                name=f"Student {i}",
                email=f"student{i}@example.com",
            ))
            students.append(st)

        # Events
        now = datetime.now()
        ev_types = ["Workshop", "Seminar", "Fest", "TechTalk", "Hackathon"]
        events = []
        for j in range(1, 8):
            college_id = ait.id if j % 2 == 1 else nhce.id
            e = crud.create_event(db, schemas.EventCreate(
                college_id=college_id,
                title=f"Event {j}",
                type=random.choice(ev_types),
                start_at=now + timedelta(days=j),
                end_at=now + timedelta(days=j, hours=3),
                capacity=200
            ))
            events.append(e)

        # Registrations & Attendance & Feedback
        rng = random.Random(42)
        for e in events:
            registered_students = rng.sample(students, k=rng.randint(5, 15))
            for s in registered_students:
                crud.register_student(db, e.id, s.id)
                # Random attendance (70% chance of present)
                present = rng.random() < 0.7
                crud.mark_attendance(db, e.id, s.id, present)
                # Some feedback
                if present and rng.random() < 0.6:
                    rating = rng.randint(3, 5)
                    crud.submit_feedback(db, e.id, s.id, rating, comment=f"Good {e.type.lower()}!")

        print("Seed complete.")
    finally:
        db.close()

if __name__ == "__main__":
    run()
