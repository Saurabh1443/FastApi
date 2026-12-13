from fastapi import FastAPI, Path, Query, HTTPException
import json
app = FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)

    return data    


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

