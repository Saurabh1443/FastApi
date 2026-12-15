from fastapi import FastAPI, Path, Query, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, model_validator, Field, computed_field
from typing import Annotated, Literal, Optional

import json
app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)

    return data 

def save_data(data):
    with open('patients.json' , 'w') as f:
        json.dump(data, f)   

class Patient(BaseModel):

    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City name')]
    age: Annotated[int, Field(..., description='Age of patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Select gender')]
    height: Annotated[float, Field(..., gt=0, description='Height in mtrs')]
    weight: Annotated[float, Field(..., gt=0, description='Weight in Kg')]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round((self.weight/self.height**2), 2)
        return bmi

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese' 

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]

@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):
    data = load_data()

    if patient_id not in data:
        raise HTTPException('Patient not found')
    
    existing_patient = data[patient_id]
    updated_patient = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient.items():
        existing_patient[key] = value

    existing_patient['id'] = patient_id
    patient_obj = Patient(**existing_patient)

    existing_patient = patient_obj.model_dump(exclude = 'id')
    data[patient_id] =  existing_patient

    save_data(data)
    return JSONResponse(status_code=200, content={'message':'fields updated'})   

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException('Patient not found')

    del data[patient_id]

    save_data(data)
    return JSONResponse(status_code=200, content={'message':'Patient deleted'}) 


@app.post('/create')
def create_patient(patient: Patient): # here as soon as we point it to pydentic model, it(request body: patient) will get auto validated and also calc BMI and verdict
    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exist')

    
    data[patient.id] = patient.model_dump(exclude = ['id'])

    # save to json
    save_data(data)

    return JSONResponse(status_code=201, content={'message':'Patient created'})


@app.get("/")
def hello():
    return {'message':'Patient Management System API'}

@app.get("/about")
def about():
    return {'message':'A fully functional API to manage your patient recs.'}


@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description = 'ID of the patient'), example = 'P001'):
    data = load_data()

    return data.get(patient_id, {'error':'Patient not found'})

# Query params  
@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description = 'sort on the basis of height, weight or bmi'), order: str = Query('asc', description = 'sort is asc or desc order')):
    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        return HTTPException(status_code=400, detail = f"Invalid fields select from {valid_fields}")

    if order not in ['asc', 'desc']:
         return HTTPException(status_code=400, detail = f"Invalid order select between asc or desc")  

    data = load_data()

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse= True if order == 'desc' else False)  
    return sorted_data    

