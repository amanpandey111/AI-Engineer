from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address
    
address_dict = {
    'city': 'gurgao',
    'state': 'haryana',
    'pin': '7655'
}

address1 = Address(**address_dict)

patient_dict = {
    'name': 'nitish',
    'gender': 'male',
    'age': 36,
    'address': address1
}

patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address)
print(patient1.address.city)


### Benefites of nested models ###
#todo better organization of related data
#todo Re-usability
#todo Readability
#todo Validation: Nested models are validated automatically-no extra work needed