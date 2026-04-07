from pydantic import BaseModel

class StudentBase(BaseModel):
    name: str
    age: int

class CreateStudent(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int
    class Config:
        from_attributes = True

class EnrollmentBase(BaseModel):
    student_id: int
    subject_name: str

class CreateEnrollment(EnrollmentBase):
    pass

class EnrollmentResponse(EnrollmentBase):
    id: int
    class Config:
        from_attributes = True
