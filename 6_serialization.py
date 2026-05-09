# How can we export our pydantic model objects to JSON or dictionaries ?
# Serialization is the process of converting an object into a format that can be easily stored or transmitted.

# what is the difference between .model_dump() and .model_dump_json() methods of pydantic models ?
# answer = model_dump() returns a dictionary representation of the model object, while model_dump_json() returns a JSON string representation of the model object.
# what is serialization ?

from pydantic import BaseModel

class Address(BaseModel):

    street: str
    city: str
    state: str
    zip_code: str

class Patient(BaseModel):

    name: str
    gender: str = 'Male'
    age: int 
    address: Address


address_dict = {'city': 'Benaras', 'state': 'UP', 'street': 'Sigra, Nagar Nigam Road', 'zip_code': '221002'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Gopal Jee', 'age': 61, 'address': address_dict}

patient1 = Patient(**patient_dict)  

temp = patient1.model_dump() 

print(temp)
print(type(temp))

temp_json = patient1.model_dump_json()
print(temp_json)
print(type(temp_json))

temp_exclude_unset = patient1.model_dump(exclude_unset=True)
print(temp_exclude_unset)
# exclude_unset=True will exclude any fields that were not explicitly set when creating the model object. In this case, since we did not set -> here 'gender'

temp_include = patient1.model_dump(include={'name', 'age'})
print(temp_include)