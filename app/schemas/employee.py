from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import date
from typing import Optional

class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    department: Optional[str] = None
    role: Optional[str] = None

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    role: Optional[str] = None

class EmployeeOut(BaseModel):
    id: int
    name: str
    email: str
    department: Optional[str]
    role: Optional[str]
    date_joined: date

    # Pydantic v2 replacement for Config
    model_config = ConfigDict(from_attributes=True)
