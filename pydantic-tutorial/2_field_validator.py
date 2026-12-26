from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: list[str]
    contact_details: dict[str, str]
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icic.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a Valid domain')

        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, name):
        return name.upper()
    
    @field_validator('age', mode='after')  #! Here the default is after because it will get a value after type coersion if you put before then you will get a value which you passed
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')
    
def update_patient_data(patient: Patient):
    # print('Here I have a full fledge output ', patient)
    print('patient Name ', patient.name)
    print('patient Age ', patient.age)
    print('patient Allergies ', patient.allergies)
    print('patient Married ', patient.married)
    print('Finally UPdated')

patient_info = {
    'name': 'Aman Pandey',
    # 'email': 'aman@gmail.com',  #! will not work
    'email': 'aman@hdfc.com',     #todo will work
    'age': '34', 
    'weight': 23,
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'phone': '243723737'
    }
}

patient1 = Patient(**patient_info)
update_patient_data(patient1)