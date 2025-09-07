# Campus Event Reporting System — Prototype

> ⚠️ IMPORTANT: This README must be written by **you** in your own words (as required by the assignment).
> Do **not** paste AI-generated content here. Use this template as a guide and fill it out personally.

## Your Understanding (write in your own words)
- What is the goal of this prototype?
- What data is tracked and why?
- What reports are required?

## How to Run (local)
1. Create a virtual environment.
2. Install dependencies from `requirements.txt`.
3. Start the API server.
4. Open the interactive docs at `/docs`.

## Example
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Seed & Demo
- Run `python -m app.seed` to insert example colleges, students, and events.
- Try endpoints in `/docs` (Swagger UI).

## Reports
- Use the report endpoints documented in `API_SPEC.md`
- Or run `python reports/generate_reports.py` to print reports in the console.

## Notes
- Mention assumptions, trade-offs, and any deviations from AI suggestions here.
- Add screenshots of your API tests and reports into `/reports/outputs/`.

This project is a Campus Event Reporting Sysytem .It allows makes it easy to register students,mark attendence,and collect feedback.It also generates reports so colleges can see which events are most populer and how actively students are participating.

Features
create colleges and students.
Add events like workshops,fests,seminars,lackathons,and talks.
students can register for events.
attendence can be marked for registered students.
students can give feddback with a rating and comments.
Report are generated for popularity,attendece,percentages,student participation,and top active students.

Data tracked
college-to know which institute is hosting events.
student-basic details of each student linked to college.
Event-includes title,type,date,and capacity.
Registration-records which student registered for which event
Attendence-marks whether the student attended.
Feedback-rating and comments from students about the event.

How to run
1).venv/Scripts/activate
2)pip install -r requiremenrs.txt
3)vuicorn ap.main:app --reload
4)https//127.0.0.1:8000-to check if the server is runnning
5)httos//127.0.0.1:8000/docs-to use swagger for testing

Testing workflow
Create a college
add student unser the college
Create an event
Register the student for the event
Mark attendance for that student
Submit feedback
Open reports and check the output

This project helped me understand how to build a backend system using FastAPI
I learned how to use Swagger for API testing
The system is useful for managing student participation in campus events.
In the future the project can be improved by adding a frontend iterface ,authentication and using a stronger database.