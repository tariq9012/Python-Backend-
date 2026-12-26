from pydantic import BaseModel, Field, EmailStr

class StudentCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(ge=18, le=60)
    email: EmailStr
    department: str

class StudentUpdate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(ge=18, le=60)
    email: EmailStr
    department: str

class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr
    department: str