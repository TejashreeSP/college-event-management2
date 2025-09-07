# API Quick Reference
(Note: Full OpenAPI is served live at `/docs` when you run the app.)

## Create College
POST /colleges
{ "name": "Acharya Institute of Technology", "code": "AIT" }

## Create Student
POST /students
{ "college_id": 1, "roll_no": "21AI001", "name": "Teju", "email": "teju@example.com" }

## Create Event
POST /events
{ "college_id": 1, "title": "Intro to FastAPI", "type": "Workshop", "start_at": "2025-09-10T10:00:00", "end_at": "2025-09-10T13:00:00", "capacity": 200 }

## Register Student
POST /events/{event_id}/register
{ "student_id": 1 }

## Mark Attendance
POST /events/{event_id}/attendance
{ "student_id": 1, "present": true }

## Submit Feedback
POST /events/{event_id}/feedback
{ "student_id": 1, "rating": 5, "comment": "Great session!" }

## Reports
GET /reports/events/popularity?type=Workshop
GET /reports/events/{event_id}/attendance
GET /reports/students/participation?student_id=1
GET /reports/students/top?limit=3
