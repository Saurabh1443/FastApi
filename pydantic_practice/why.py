from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    # By default the fields are required
    name: Annotated[str, Field(max_length=50, title='Patient name', description='give name in no more than 50 char')]
    email: EmailStr
    linkdin: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: float = Field(gt=0, lt=120, strict=True) # strict prevents auto type coersion, like '48' won't get converted auto to 48.0
    allergies: Optional[List[str]] = Field(default=None, max_length=5)
    contact_details: Dict[str, str] 

patient_info = {'name':'Patient-1', 'linkdin': 'https://www.linkedin.com/in/saurabh-ranjan-504235217/', 'age':20,'email':'1@gmail.com', 'weight':'48', 'contact_details':{'email':'test@gmail.com'}}

patient1 = Patient(**patient_info)

print(f"name: {patient1.name}, email: {patient1.email} age: {patient1.age}, linkdin: {patient1.linkdin} weight: {patient1.weight}, allergies: {patient1.allergies}, contact: {patient1.contact_details}")
