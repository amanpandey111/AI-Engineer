from pydantic import BaseModel, EmailStr, model_validator

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: list[str]
    contact_details: dict[str, str]
    
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patient older than 60 must have emergencey contact')
        return model
    
patient_info = {
    'name': 'Aman Pandey',
    # 'email': 'aman@gmail.com',  #! will not work
    'email': 'aman@hdfc.com',     #todo will work
    # 'age': '34', # In this case the model validator will work
    'age': '64', # In this case the model validator will not work
    'weight': 23,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'phone': '243723737',
        'emergency': '7658753467' #todo this is important to write when the age it > 60 because model validator
    }
}

def update_patient_data(patient: Patient):
    # print('Here I have a full fledge output ', patient)
    print('patient Name ', patient.name)
    print('patient Age ', patient.age)
    print('patient Allergies ', patient.allergies)
    print('patient Married ', patient.married)
    print('Finally UPdated')

patient1 = Patient(**patient_info)
update_patient_data(patient1)