from pydantic import BaseModel, model_validator
from typing import List, Dict, Optional, Annotated
from pydantic import EmailStr, Field

class Patient(BaseModel):

    name: str
    age: int 
    email: EmailStr
    weight: float 
    married: bool
    allergies: Optional[List[str]]
    contact_info: Dict[str, str]

    # before model is a dict and after model is an object of the class.
    @model_validator(mode='after')
    def validate_emergency_contact(self):
        if self.age > 60 and 'emergency_contact' not in self.contact_info:
            raise ValueError("Emergency contact is required for patients above 60 years of age")
        return self



def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.contact_info.values())

    print("inserted patient successfully")

def update_patient(patient: Patient):

    print("updated patient successfully")

patient_info = Patient(name="Gopal Jee", age=61, email="gopal.jee@example.com", weight=70.5, married=False, allergies=["pollen", "dust"], 
                       contact_info={"Phone": "956-123-4567", "emergency_contact": "987-654-3210"})

# correct way to duplicate a model object.
patient1 = patient_info.model_copy()

insert_patient(patient1)
update_patient(patient1)