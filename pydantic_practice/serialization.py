from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: str
    address: Address


address = {'city':"new_city", "state":"HSR", "pin":"456765"}
address1 = Address(**address)

patient = {'name':'nitish', 'gender':'male', 'age':'22', 'address':address1}
patient1 = Patient(**patient)

print(f"name: {patient1.name}, gender: {patient1.gender}, city: {patient1.address.city}")

temp = patient1.model_dump() # export pydentic model obj to python dict
print(temp, " ", type(temp))


temp_json = patient1.model_dump_json() # export pydentic model to json/str
print(temp_json, " ", type(temp_json))
