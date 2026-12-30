from pydantic import BaseModel
from typing import Optional


class ReceptionDocumentCreate(BaseModel):
    applicationId: str
    applicantName: str
    documentName: str
    status: str = "Pending"
    date: str


class ReceptionDocumentUpdate(BaseModel):
    status: Optional[str] = None
    date: Optional[str] = None


class ReceptionDocumentOut(ReceptionDocumentCreate):
    id: int

    class Config:
        from_attributes = True


class ReceptionAssessmentCreate(BaseModel):
    applicationId: str
    applicantName: str
    assessmentDate: str
    notes: str = ""
    result: str = "Pending"


class ReceptionAssessmentUpdate(BaseModel):
    result: Optional[str] = None
    notes: Optional[str] = None


class ReceptionAssessmentOut(ReceptionAssessmentCreate):
    id: int

    class Config:
        from_attributes = True


class AdmissionCreate(BaseModel):
    fullName: str
    gender: str
    age: int
    dateOfBirth: str = ""
    phone: str
    address: str = ""
    guardianName: str = ""
    guardianPhone: str = ""
    relationship: str = ""
    medicalCondition: str = ""
    careRequirement: str = "Regular assistance"
    preferredRoom: str = "Shared Room"
    allocatedRoom: str = ""
    admissionDate: str = ""
    applicationDate: str = ""
    status: str = "Pending"
    notes: str = ""


class AdmissionOut(AdmissionCreate):
    id: int
    applicationId: str

    class Config:
        from_attributes = True


class VisitorUpdate(BaseModel):
    status: Optional[str] = None
    visitDate: Optional[str] = None
    visitTime: Optional[str] = None


class VisitorOut(BaseModel):
    id: int
    visitorId: str
    name: str
    email: str
    phone: str
    resident: str
    relationship: str
    visitDate: str
    visitTime: str
    purpose: str
    status: str

    class Config:
        from_attributes = True


class RoomOut(BaseModel):
    id: int
    roomNumber: str
    roomType: str
    floor: str
    capacity: int
    occupied: int
    status: str

    class Config:
        from_attributes = True
