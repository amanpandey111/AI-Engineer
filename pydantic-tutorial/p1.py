from pydantic import BaseModel
from typing import Optional

class Patient(BaseModel):
    name: str
    age: int
    weight: float
    married: bool
    allergies: list[str]
    contact_details: dict[str, str]
    city: Optional[str] = None

def insert_patient_data(patient: Patient):
    print('Inserting patient data into the database...')
    print(f'Name: {patient.name}, Age: {patient.age}')
    print("Data Inserted successfully!")

def update_patient_data(patient: Patient):
    print('Updating patient data in the database...')
    print(f'Name: {patient.name}, Age: {patient.age}')
    print("Data Updated successfully!")

patient_data_static = {
    'name': 'John Doe',
    'age': 30,
    'weight': 70.5,
    'married': False,
    'allergies': ['Peanuts', 'Shellfish'],
    'contact_details': {
        'phone': '123-456-7890',
        'email': 'john.doe@example.com'
    }
}

patient_data = Patient(**patient_data_static)
patient1 = Patient(**patient_data_static)
insert_patient_data(patient_data)
update_patient_data(patient1)

# Hey I am doing this to commit my first change