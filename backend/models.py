from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class Resource(BaseModel):
    id: Optional[str] = None
    name: str
    description: str = ""
    category: str
    phone: str
    location: str = ""
    isEmergency: bool = False
    createdAt: datetime = Field(default_factory=datetime.utcnow)
    updatedAt: datetime = Field(default_factory=datetime.utcnow)
    createdBy: Optional[str] = None

class ResourceCreate(BaseModel):
    name: str
    description: str = ""
    category: str
    phone: str
    location: str = ""
    isEmergency: bool = False

class ResourceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    isEmergency: Optional[bool] = None

class User(BaseModel):
    id: Optional[str] = None
    username: str
    password: str
    name: str
    role: str = "RA"
    createdAt: datetime = Field(default_factory=datetime.utcnow)

class UserCreate(BaseModel):
    username: str
    password: str
    name: str

class UserLogin(BaseModel):
    username: str
    password: str

class Category(BaseModel):
    id: Optional[str] = None
    name: str
    description: str = ""