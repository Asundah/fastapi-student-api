from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List
from datetime import date, datetime

app = FastAPI (
    title = "Student Management API"
)

# In Memory Storage
students = []
student_id_counter = 1

# PYDANTIC MODELS (Data Validation)
class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    grade: str
    age: int

    # Custom validator for age
    @validator('age')
    def validate_age(cls, v):
        if v<5 or v>100:
            raise ValueError('Age must be between 5 and 100')
        return v
        
    
    @validator('grade')
    def validate_grade(cls, v):
        v = v.upper()
        if v not in ['A', 'B', 'C', 'D', 'F']:
            raise ValueError('Grade must be A, B, C, D or F')
        return v
    
class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    grade: str
    age: int
    created_at: datetime

# API ENDPOINTS
@app.post("/students", response_model=StudentResponse)
def create_student(student:StudentCreate):
    global student_id_counter
    new_student = student.dict()
    new_student["id"] = student_id_counter
    new_student["created_at"] = datetime.now()
    students.append(new_student)
    student_id_counter += 1
    return new_student

@app.get("/students", response_model=List[StudentResponse])
def get_students(
    grade: Optional[str]=None,
    min_age: Optional[int]=Query(None, ge=0),
    max_age: Optional[int]=Query(None, le=150)
) :
    result = students
    if grade:
        result = [s for s in result if s["grade"] == grade.upper()]

    if min_age:
        result = [s for s in result if s["age"] >= min_age]

    if max_age:
        result = [s for s in result if s["age"] <= max_age]

    return result

@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id:int):
    for student in students:
        if student["id"] == student_id:
            return student
        raise HTTPException (status_code=404, detail="Student not found")
    
@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            students.pop(index)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detil="Student not found")

@app.get("/")
def root():
    return {"message": "Welcome to Student Management API! Visit /docs for documentation."}