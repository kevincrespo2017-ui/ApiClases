from pydantic import BaseModel

class Student(BaseModel):
    id: int
    nombre: str
    correo: str
    carrera: str