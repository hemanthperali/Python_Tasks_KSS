from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

# Create FastAPI application
app = FastAPI()


# Create Student model with required fields
class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str
    marks: int


# Create an empty list to store student records
students = []

# Home API - Display welcome message
@app.get("/")
def home():
    return {"message": "Welcome to Student Management System"}


# POST API - Add a new student
@app.post("/students")
def create_student(student: Student):
    # Add student details to the list
    students.append(student)

    # Return success message and student data
    return {"message": "Student added successfully", "data": student}


# GET API - Get all students
@app.get("/students")
def get_students():
    # Return all student records
    return students


# GET API - Get student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    # Search for the student using ID
    for student in students:
        if student.id == student_id:
            return student

    # Return error if student is not found
    raise HTTPException(status_code=404, detail="Student not found")


# PUT API - Update student details
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    # Search for the student using ID
    for index, student in enumerate(students):
        if student.id == student_id:

            # Replace old student details with new details
            students[index] = updated_student

            # Return success message and updated data
            return {"message": "Updated successfully", "data": updated_student}

    # Return error if student is not found
    raise HTTPException(status_code=404, detail="Student not found")


# DELETE API - Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    # Search for the student using ID
    for index, student in enumerate(students):
        if student.id == student_id:

            # Remove student from the list
            deleted = students.pop(index)

            # Return success message and deleted data
            return {"message": "Deleted successfully", "data": deleted}

    # Return error if student is not found
    raise HTTPException(status_code=404, detail="Student not found")
