from fastapi import APIRouter, HTTPException
from ResultFlow.models.student_model import Student
from ResultFlow.database.db import students

router = APIRouter()

# Add student marks
@router.post("/students")
def add_student(student: Student):

    # duplicate check
    for i in students:
        if i["id"] == student.id:
            raise HTTPException(
                status_code=400,
                detail="Student Id already exists"
            )

    # marks validation
    for mark in student.marks:
        if mark < 0 or mark > 100:
            raise HTTPException(
                status_code=400,
                detail="Marks should be between 0 and 100"
            )

    students.append(student.dict())

    return {
        "message": "Student added successfully"
    }


# Show all students
@router.get("/students")
def get_students():
    return students


# Show one student summary
@router.get("/students/{student_id}")
def student_summary(student_id: int):

    for i in students:
        if i["id"] == student_id:

            total = sum(i["marks"])
            average = total / len(i["marks"])
            result = "Pass" if average >= 35 else "Fail"

            return {
                "name": i["name"],
                "total_marks": total,
                "average_marks": average,
                "result": result
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )