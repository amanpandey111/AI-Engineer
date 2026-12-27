import json
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Path, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field

app = FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(..., description="ID of the patient", examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City where the patient is living')]
    age: Annotated[int, Field(..., description='Age of the patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient iin mtrs')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kgs')]
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2), 2)
        return bmi
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Overweight'
        else:
            return 'Obese'

class PatientUpdate(BaseModel):
    name: Annotated[str | None, Field(default=None)]
    city: Annotated[str | None, Field(default=None)]
    age: Annotated[int | None, Field(default=None, gt=0)]
    gender: Annotated[Literal['male', 'femal', 'others'] | None, Field(default=None)]
    height: Annotated[float | None, Field(default=None, gt=0)]
    weight: Annotated[float | None, Field(default=None, gt=0)]

def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f, indent=4)

@app.get("/")
def hello():
    return {'message': 'Patient Management System API is running successfully.'}

@app.get('/about')
def about():
    return {'message': "This is a Patient Management System API built using FastAPI. It allows you to manage patient records, including adding, retrieving, updating, and deleting patient information."}

@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description="Hey Id of the patient is required", example="P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    # return {'message': f'Patient with ID {patient_id} not found.'}
    raise HTTPException(status_code=404, detail=f'Patient with ID {patient_id} not found.')

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description="sort on the basis of height, weight or bmi"), order: str = Query('asc', description="sort in ascending or descending order")):
    valid_field = ['height', 'weight', 'bmi']
    if sort_by not in valid_field:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Please choose from {valid_field}.")
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order. Please choose 'asc' or 'desc'.")
    sorted_data = sorted(load_data().values(), key=lambda x: x.get(sort_by, 0), reverse=(order == 'desc'))
    return sorted_data

@app.post('/create')
def create_patient(patient: Patient):
    
    # load existing data
    data = load_data()
    
    # check if patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient Already exists')
    
    # new patient add to the database
    data[patient.id] = patient.model_dump(exclude=['id'])
    
    # save into the json file
    save_data(data)
    return JSONResponse(status_code=201, content={'message': 'Patient Created Successfully'})

@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):
    
    data = load_data()
    
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient Not Found')
    
    existing_patient_info = data[patient_id]
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value
    
    # Now the issue is bmi and verdict
    existing_patient_info['id'] = patient_id
    patient_dynamic_obj = Patient(**existing_patient_info)
    existing_patient_info = patient_dynamic_obj.model_dump(exclude='id') # pydantic object to dict
        
    #todo Add this Dict to data
    data[patient_id] = existing_patient_info
    
    # save data
    save_data(data)
    
    return JSONResponse(status_code=200, content={ 'message': 'Patient Updated' })

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient Does not exists')
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200, content={ 'message': 'Patient deleted successfully' })