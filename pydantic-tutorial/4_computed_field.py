from pydantic import BaseModel, EmailStr, computed_field

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool
    allergies: list[str]
    contact_details: dict[str, str]
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2), 2)
        return bmi
    

def update_patient_data(patient: Patient):
    # print('Here I have a full fledge output ', patient)
    print('patient Name ', patient.name)
    print('patient Age ', patient.age)
    print('patient Allergies ', patient.allergies)
    print('patient Married ', patient.married)
    print('Computed bmi field ', patient.bmi)
    print('Finally UPdated')
    
patient_info = {
    'name': 'Aman Pandey',
    # 'email': 'aman@gmail.com',  #! will not work
    'email': 'aman@hdfc.com',     #todo will work
    'age': '34',
    'weight': 75.2,  # kgs
    'height': 1.72,  # mtrs
    'married': True,
    'allergies': ['pollen', 'dust'],
    'contact_details': {
        'phone': '243723737'
    }
}

patient1 = Patient(**patient_info)
update_patient_data(patient1)