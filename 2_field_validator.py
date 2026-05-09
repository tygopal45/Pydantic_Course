from pydantic import BaseModel, field_validator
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

    @field_validator('email')
    @classmethod
    def validateemail(cls, value):

        valid_domains = ["sbi.com", "hdfc.com", "icici.com"]
        # we need to extract the part after @ in the email to check if it is in the valid domains list.
        domain_name = value.split ('@')[1]
        if domain_name not in valid_domains:
            raise ValueError("Not a valid email domain name")
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if value > 0 and value < 121:
            return value
        else:
            raise ValueError("Age must be between 1 and 120")
        


def insert_patient(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.contact_info.values())

    print("inserted patient successfully")

def update_patient(patient: Patient):

    print("updated patient successfully")

patient_info = Patient(name="Gopal Jee", age='21', email="gopal.jee@sbi.com", weight=70.5, married=False, allergies=["pollen", "dust"], 
                       contact_info={"Phone": "956-123-4567"})

# correct way to duplicate a model object.
patient1 = patient_info.model_copy()

# tell me how after and before mode operate ?
# The 'before' mode is used to validate or transform a field before it is processed by the model.
# The 'after' mode is used to validate or transform a field after it has been processed by the model.
# what does processed by the model means ?
# Processed by the model means that the field has been validated and transformed according to its type 
# and any defined validators or transformers.


insert_patient(patient1)
update_patient(patient1)