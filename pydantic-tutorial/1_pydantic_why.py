from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import Optional, Annotated

class Patient(BaseModel):
    # name: str = Field(max_length=60)
    name: Annotated[str, Field(max_length=60, title="Patient Name", description="Full name of the patient")]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    # weight: float = Field(gt=0)
    weight: Annotated[float, Field(gt=0, strict=True)] #! Here the reason why i wrote strict true because I want to make sure that the weight is a float and not an int. If I don't use strict true then it will accept int as well.
    married: Annotated[bool, Field(default=False, description="Marital status of the patient")]
    # allergies: Optional[list[str]] = Field(max_length=5)
    allergies: Annotated[Optional[list[str]], Field(default=None, max_length=5)]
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
    'email': 'john.doe@gmail.com',
    'linkedin_url': 'https://www.linkedin.com/in/johndoe',
    # 'weight': '50.7', # Without strcit
    'weight': 50.7, #todo With strict
    'married': False,
    'allergies': ['Peanuts', 'Shellfish'],
    'contact_details': {
        'phone': '123-456-7890',
        # 'email': 'john.doe@example.com'
    }
}

patient_data = Patient(**patient_data_static)
# patient1 = Patient(**patient_data_static)
insert_patient_data(patient_data)
# update_patient_data(patient1)

# Hey I am doing this to commit my first change