from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str
    
class Patient(BaseModel):
    name: str
    gender: str = 'Male'
    age: str
    address: Address
    
adress_dict = {
    'city': 'Hyderabad',
    'state': 'Telangana',
    'pin': '767889',
}

adress1 = Address(**adress_dict)

# patient_dict = {
#     'name': 'aman',
#     'gender': 'male',
#     'age': '122',
#     'address': adress1
# }
patient_dict = {
    'name': 'aman',
    'age': '122',
    'address': adress1
}

patient1 = Patient(**patient_dict)

# temp_dict = patient1.model_dump() #todo this will give a dictionary
# temp_dict = patient1.model_dump(include=['name', 'age']) #todo this will give a dictionary: this is for what need to include
# temp_dict = patient1.model_dump(exclude=['name', 'age']) #todo this will give a dictionary: this is for what need to exclude
# temp_dict = patient1.model_dump(exclude={ 'address': ['state'] }) #todo this will give a dictionary: this is for what need to exclude
temp_dict = patient1.model_dump(exclude_unset=True) #todo Now Even we have gender default Male but as we did not set it won't display

temp_json = patient1.model_dump_json() #todo this will give a json

print('my temp', temp_dict)
# print('typeOf temp', type(temp_dict))

# print('This is my json', temp_json)
# print('This is my TypeOf json', type(temp_json))