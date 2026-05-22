from pydantic import BaseModel,Field,field_validator
from typing import List
class Student(BaseModel):
    id:int=Field(gt=0)
    name: str=Field(min_length=1)
    marks: list[int]



