from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

app = FastAPI()

class patient(BaseModel):
    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient', examples=['Shaniyaz'])]
    city: Annotated[str, Field(..., description='city of the patient', examples=['Meerut'])]
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the patient')]
    gender:  Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]

@app.get('/')
def hello():
    return {'message':'Health management system'}

@app.post('/create')

def Create_Patient(patient: patient):
    return {'message': f'Patient: {patient.name} is added succesfully', 'data': patient}