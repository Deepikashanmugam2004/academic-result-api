#Student Result API (FastAPI)

A simple FastAPI CRUD project to manage student marks and calculate results without using any database. Data is stored temporarily using Python lists.

Features

- Add Student with marks
- Get all students
- Get student by ID
- Calculate total, average & result (Pass/Fail)
- Duplicate ID validation
- Marks validation (0–100 range)

Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic

Project Structure

academic-result-api/
│
├── main.py
├── README.md
│
└── ResultFlow/
    ├── models/
    │   └── student_model.py
    │
    ├── database/
    │   └── db.py
    │
    └── routes/
        └── student_routes.py

#1. Install dependencies
pip install fastapi uvicorn

##2. Run project
py main.py

##Open browser
http://127.0.0.1:8000/docs


##API Endpoints

##Add Student
POST /students

Request:
{
  "id": 1,
  "name": "Ravi",
  "marks": [80, 90, 75]
}


#Get All Students
GET /students

##Get Student Result
GET /students/{student_id}

Example:
/students/1

Response:
{
  "name": "Ravi",
  "total_marks": 245,
  "average_marks": 81.6,
  "result": "Pass"
}

##Result Logic

- Total = sum of marks
- Average = total / number of subjects
- Pass = average >= 35
- Fail = average < 35

##Validation Rules

- ID must be unique
- Name cannot be empty
- Marks must be between 0 and 100

##Sample Output

{
  "name": "Ravi",
  "total_marks": 245,
  "average_marks": 81.6,
  "result": "Pass"
}
