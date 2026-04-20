from fastapi import APIRouter, Depends, HTTPException
from .models import Student
from .security import verify_api_key

router = APIRouter()

students = []

@router.post("/students", dependencies=[Depends(verify_api_key)])
def create_student(student: Student):
    students.append(student)
    return {"message": "Estudiante creado correctamente", "data": student}

@router.get("/students", dependencies=[Depends(verify_api_key)])
def get_students():
    return students

@router.get("/students/{student_id}", dependencies=[Depends(verify_api_key)])
def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail="Estudiante no encontrado")

@router.put("/students/{student_id}", dependencies=[Depends(verify_api_key)])
def update_student(student_id: int, updated_student: Student):
    for i, student in enumerate(students):
        if student.id == student_id:
            students[i] = updated_student
            return {"message": "Estudiante actualizado correctamente", "data": updated_student}
    raise HTTPException(status_code=404, detail="Estudiante no encontrado")

@router.delete("/students/{student_id}", dependencies=[Depends(verify_api_key)])
def delete_student(student_id: int):
    for i, student in enumerate(students):
        if student.id == student_id:
            deleted = students.pop(i)
            return {"message": "Estudiante eliminado correctamente", "data": deleted}
    raise HTTPException(status_code=404, detail="Estudiante no encontrado")