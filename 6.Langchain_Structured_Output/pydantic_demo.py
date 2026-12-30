from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Student(BaseModel):

    name : str
    age : Optional[int] = None
    email : EmailStr
    cgpa : float = Field(gt=0,lt=10,default=5,description="A decimal value representing the CGPA of the student")

# 1st way

# new_student = Student(name=90)
# print(new_student)

# ---------------------

# 2nd Way Dictionary Unpacking

new_student = {"name":"Adii","age":"54","email":"abc@gmail.com","cgpa":9}

student = Student(**new_student)

print(student.model_dump())
print(student.model_dump_json())