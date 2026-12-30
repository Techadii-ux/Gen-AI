from typing import TypedDict

class Person(TypedDict):

    name : str
    age : str

# new_peron : Person = {"name":'Aditya','age':35}

student = {"name":'Aditya','age':35}

new_person = Person(**student)
print(new_person.name)