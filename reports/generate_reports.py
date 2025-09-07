# Simple console reports using the same DB as the API
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.database import SessionLocal, engine
from app.models import Base

def run():
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()
    try:
        print("\n=== Event Popularity (registrations) ===")
        rows = db.execute(text('''
        SELECT e.id, e.title, e.type, COUNT(r.id) AS registrations
        FROM events e
        LEFT JOIN registrations r ON r.event_id = e.id
        GROUP BY e.id
        ORDER BY registrations DESC;
        ''')).fetchall()
        for row in rows:
            print(dict(row._mapping))

        print("\n=== Attendance % per Event ===")
        rows = db.execute(text('''
        SELECT e.id, e.title,
               CASE WHEN COUNT(r.id)=0 THEN 0.0
                    ELSE ROUND(100.0 * SUM(CASE WHEN a.present THEN 1 ELSE 0 END) / COUNT(r.id), 2)
               END AS attendance_pct
        FROM events e
        LEFT JOIN registrations r ON r.event_id = e.id
        LEFT JOIN attendance a ON a.event_id = e.id AND a.student_id = r.student_id
        GROUP BY e.id
        ORDER BY attendance_pct DESC;
        ''')).fetchall()
        for row in rows:
            print(dict(row._mapping))

        print("\n=== Average Feedback per Event ===")
        rows = db.execute(text('''
        SELECT e.id, e.title, ROUND(AVG(f.rating), 2) AS avg_rating
        FROM events e
        LEFT JOIN feedback f ON f.event_id = e.id
        GROUP BY e.id
        ORDER BY avg_rating DESC;
        ''')).fetchall()
        for row in rows:
            print(dict(row._mapping))

        print("\n=== Student Participation (attended count) ===")
        rows = db.execute(text('''
        SELECT s.id AS student_id, s.name, COUNT(a.id) AS attended_events
        FROM students s
        LEFT JOIN attendance a ON a.student_id = s.id AND a.present = 1
        GROUP BY s.id
        ORDER BY attended_events DESC;
        ''')).fetchall()
        for row in rows:
            print(dict(row._mapping))

        print("\n=== Top 3 Most Active Students ===")
        rows = db.execute(text('''
        SELECT s.id, s.name, COUNT(a.id) AS attended
        FROM students s
        JOIN attendance a ON a.student_id = s.id AND a.present = 1
        GROUP BY s.id
        ORDER BY attended DESC
        LIMIT 3;
        ''')).fetchall()
        for row in rows:
            print(dict(row._mapping))

    finally:
        db.close()

if __name__ == '__main__':
    run()
