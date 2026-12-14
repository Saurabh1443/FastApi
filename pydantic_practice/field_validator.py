from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

# we need to implement a validator as email muct contain @hdfc.com

class Patient(BaseModel):
    # By default the fields are required
    name: str
    email: EmailStr
    age: int
    weight: float
    allergies: List[str] = None
    contact_details: Dict[str, str] 

    # single field level validation
    @field_validator('email', mode='after') # mode means you get value before or after type coersion/data type validation
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']

        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('not a valid domain')

        return value 

    # cross field validation
    @model_validator(mode='after')
    def validate_age_against_weight(self):
        if self.age < 18 and self.weight > 100:
            raise ValueError('Weight cannot exceed 100 for patients below 18')

        return self

    # use it to compute a property based on some pre existing field
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round((self.weight/self.age**2), 2)
        return bmi

patient_info = {'name':'Patient-1', 'age':20,'email':'1@hdfc.com', 'weight':'48', 'contact_details':{'email':'test@gmail.com'}}

patient1 = Patient(**patient_info)

print(f"name: {patient1.name}, email: {patient1.email} age: {patient1.age},  weight: {patient1.weight}, BMI: {patient1.bmi} allergies: {patient1.allergies}, contact: {patient1.contact_details}")

    