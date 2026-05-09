from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):

    name: str
    age: int 
    email: EmailStr
    weight: float # kgs
    height: float # meters
    married: bool
    allergies: List[str]
    contact_info: Dict[str, str]

    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = self.weight / (self.height ** 2)
        return round(bmi, 2)
    

def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print('BMI', patient.calculate_bmi)
    print(patient.contact_info.values())

    print("inserted patient successfully")

def update_patient(patient: Patient):

    print("updated patient successfully")

patient_info = Patient(name="Gopal Jee", age=61, email="gopal.jee@example.com", weight=70.5, height=1.75, married=False, allergies=["pollen", "dust"], 
                       contact_info={"Phone": "956-123-4567", "emergency_contact": "987-654-3210"})

# correct way to duplicate a model object.
patient1 = patient_info.model_copy()

insert_patient(patient1)

