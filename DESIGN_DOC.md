# Design Document — Campus Event Reporting System

## Goal
A minimal, working prototype for a campus event management reporting subsystem that supports:
- Event creation (admin)
- Student registration
- Attendance tracking
- Feedback collection (1–5 rating)
- Reports: popularity, attendance %, student participation
- Bonus: Top 3 most active students; filter by event type

## Scope (Prototype)
Single service using FastAPI + SQLite. This can be deployed locally or packaged into Docker.
The focus is on clarity and correctness, not production hardening.

## Data We Track
- **College**: name, domain
- **Student**: belongs to a college (roll_no unique per college), name, email
- **Event**: college, title, type (Workshop/Fest/Seminar/TechTalk/Hackathon), start/end, capacity (optional)
- **Registration**: (student, event) unique pair
- **Attendance**: (student, event) with present boolean, check-in timestamp
- **Feedback**: (student, event) rating 1–5 and optional comment (one feedback per (student,event))

## Database Schema (Relational)
**Tables**
- colleges(id, name, code, created_at)
- students(id, college_id→colleges.id, roll_no, name, email, created_at)
- events(id, college_id→colleges.id, title, type, start_at, end_at, capacity, created_at)
- registrations(id, event_id→events.id, student_id→students.id, registered_at, UNIQUE(event_id, student_id))
- attendance(id, event_id→events.id, student_id→students.id, present, checked_in_at, UNIQUE(event_id, student_id))
- feedback(id, event_id→events.id, student_id→students.id, rating, comment, created_at, UNIQUE(event_id, student_id))

**Indexes**
- students(college_id, roll_no) UNIQUE
- events(college_id, type)
- registrations(event_id), attendance(event_id), feedback(event_id)

## ER Diagram (Mermaid)
```mermaid
erDiagram
  COLLEGES ||--o{ STUDENTS : has
  COLLEGES ||--o{ EVENTS   : hosts

  STUDENTS ||--o{ REGISTRATIONS : registers
  STUDENTS ||--o{ ATTENDANCE    : checks_in
  STUDENTS ||--o{ FEEDBACK      : rates

  EVENTS ||--o{ REGISTRATIONS : includes
  EVENTS ||--o{ ATTENDANCE    : records
  EVENTS ||--o{ FEEDBACK      : collects

  COLLEGES {
    int id PK
    string name
    string code
    datetime created_at
  }
  STUDENTS {
    int id PK
    int college_id FK
    string roll_no
    string name
    string email
    datetime created_at
  }
  EVENTS {
    int id PK
    int college_id FK
    string title
    string type
    datetime start_at
    datetime end_at
    int capacity
    datetime created_at
  }
  REGISTRATIONS {
    int id PK
    int event_id FK
    int student_id FK
    datetime registered_at
  }
  ATTENDANCE {
    int id PK
    int event_id FK
    int student_id FK
    bool present
    datetime checked_in_at
  }
  FEEDBACK {
    int id PK
    int event_id FK
    int student_id FK
    int rating
    string comment
    datetime created_at
  }
```
## API Design (Selected)
- `POST /colleges` — create college
- `POST /students` — create student
- `POST /events` — create event
- `POST /events/{event_id}/register` — register a student
- `POST /events/{event_id}/attendance` — mark attendance
- `POST /events/{event_id}/feedback` — submit feedback
- `GET  /reports/events/popularity` — registrations per event (with optional `type` filter)
- `GET  /reports/events/{event_id}/attendance` — attendance % and counts
- `GET  /reports/students/participation?student_id=...` — attended count per student
- `GET  /reports/students/top?limit=3` — Top-N most active students (by attended events)

All endpoints are JSON-based. Authentication is out-of-scope for the prototype.

## Workflows (High-level)
**Registration → Attendance → Reporting**
1. Admin creates event.
2. Student registers.
3. On event day, student checks-in → recorded as attendance.
4. Student gives feedback (optional).
5. Reports query aggregate tables to compute metrics.

## Assumptions & Edge Cases
- Duplicate registration prevented via UNIQUE(event_id, student_id).
- A student can only submit one feedback per event (update allowed in API to replace).
- Attendance can be toggled but constrained to one record per (student,event).
- Cancelled events would be modelled via a future `status` column (not implemented here).
- For scale (~50 colleges × 500 students × ~20 events/semester), SQLite is fine for prototype. 
  For production, use Postgres and add pagination, proper indexing, and background jobs for heavy reports.

## Scale Choices
- Event IDs are globally unique (simplifies references). College scoping provided via `college_id` on events.
- One large dataset shared across colleges with college_id foreign key is used. For hard multi-tenancy,
  add row-level security or schema-per-tenant in Postgres.
