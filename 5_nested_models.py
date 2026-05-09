from pydantic import BaseModel

class Address(BaseModel):

    street: str
    city: str
    state: str
    zip_code: str

class Patient(BaseModel):

    name: str
    age: int 
    address: Address


address_dict = {'city': 'Benaras', 'state': 'UP', 'street': 'Sigra, Nagar Nigam Road', 'zip_code': '221002'}

# dictionary unpacking
address1 = Address(**address_dict)

patient_dict = {'name': 'Gopal Jee', 'age': 61, 'address': address_dict}

patient1 = Patient(**patient_dict)  

print(patient1)
print(patient1.address)
print(patient1.address.city)
print(patient1.address.state)

print(patient1.age)