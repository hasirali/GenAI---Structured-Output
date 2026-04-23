# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

# load_dotenv()

class Student(BaseModel):
    name: str = 'User' # this is a default value if no value is passed for the name key
    age: Optional[int] = None
    email: EmailStr
    cgpa: float= Field(gt=0, lt=10, default=0 , description='cgpa of student')

new_student = {'name': 'Hasir Ali', 'age': 25, 'email': 'hasir.ali@example.com', 'cgpa':9}
# new_student = {} # this will give default value
# new_student = {'name': 'Hasir Ali', 'age': 25} # this will override the default value

student = Student(**new_student)  # IT will give a pydantic object and you can convert it later
# The '**' operator takes the dictionary keys ('name') and values ('Hasir Ali') 
# and 'unpacks' them so they look like this: Student(name='Hasir Ali').

print(student)
# print(type(student))

