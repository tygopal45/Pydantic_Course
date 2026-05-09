from pydantic import BaseModel
from typing import List, Dict, Optional, Annotated
from pydantic import EmailStr, Field

class Patient(BaseModel):

    name: Annotated[str, Field(default = "Jasprit Bumrah",min_length=2, max_length=50, title="Patient Name", description="The name of the patient", examples=["Gopal Jee", "Prajwal Mishra"])]
    age: int = Field(gt=0, lt=121)
    email: EmailStr
    weight: float = Field(gt=0)
    married: Optional[bool]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_info: Dict[str, str]


def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.contact_info.values())

    print("inserted patient successfully")

def update_patient(patient: Patient):

    print("updated patient successfully")

patient_info = Patient(name="Gopal Jee", age=21, email="gopal.jee@example.com", weight=70.5, married=False, allergies=["pollen", "dust"], 
                       contact_info={"Phone": "956-123-4567"})

# correct way to duplicate a model object.
patient1 = patient_info.model_copy()

insert_patient(patient1)
update_patient(patient1)