from pydantic import BaseModel

class Student(BaseModel):

    name : str

# 1st way

# new_student = Student(name=90)
# print(new_student)

# ---------------------

# 2nd Way Dictionary Unpacking

new_student = {"name":"Adii"}
student = Student(**new_student)

print(student)