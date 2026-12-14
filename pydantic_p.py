from pydantic import BaseModel

class Student(BaseModel):
    name:str
    age:float
    course:str

student = Student(name="lokesh", age="87.6", course="GenAI")
print(student)
