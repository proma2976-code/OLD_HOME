from sqlalchemy import Column, Integer, String, Text
from database import Base


class ReceptionDocumentModel(Base):
    __tablename__ = "reception_documents"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    applicationId = Column(String(50), nullable=False, index=True)
    applicantName = Column(String(150), nullable=False)
    documentName = Column(String(200), nullable=False)
    status = Column(String(50), nullable=False, default="Pending")
    date = Column(String(20), nullable=False)


class ReceptionAssessmentModel(Base):
    __tablename__ = "reception_assessments"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    applicationId = Column(String(50), nullable=False, index=True)
    applicantName = Column(String(150), nullable=False)
    assessmentDate = Column(String(20), nullable=False)
    notes = Column(Text, nullable=False, default="")
    result = Column(String(50), nullable=False, default="Pending")


class AdmissionModel(Base):
    __tablename__ = "admissions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    applicationId = Column(String(50), unique=True, nullable=False, index=True)
    fullName = Column(String(150), nullable=False)
    gender = Column(String(20), nullable=False)
    age = Column(Integer, nullable=False)
    dateOfBirth = Column(String(20), nullable=False, default="")
    phone = Column(String(30), nullable=False)
    address = Column(String(255), nullable=False, default="")
    guardianName = Column(String(150), nullable=False, default="")
    guardianPhone = Column(String(30), nullable=False, default="")
    relationship = Column(String(50), nullable=False, default="")
    medicalCondition = Column(Text, nullable=False, default="")
    careRequirement = Column(String(100), nullable=False, default="Regular assistance")
    preferredRoom = Column(String(100), nullable=False, default="Shared Room")
    allocatedRoom = Column(String(50), nullable=False, default="")
    admissionDate = Column(String(20), nullable=False, default="")
    applicationDate = Column(String(20), nullable=False, default="")
    status = Column(String(50), nullable=False, default="Pending")
    notes = Column(Text, nullable=False, default="")


class VisitorModel(Base):
    __tablename__ = "visitors"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    visitorId = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), nullable=False, default="")
    phone = Column(String(30), nullable=False, default="")
    resident = Column(String(150), nullable=False, default="")
    relationship = Column(String(50), nullable=False, default="")
    visitDate = Column(String(20), nullable=False)
    visitTime = Column(String(20), nullable=False)
    purpose = Column(String(255), nullable=False, default="")
    status = Column(String(50), nullable=False, default="Pending")


class RoomModel(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    roomNumber = Column(String(50), unique=True, nullable=False, index=True)
    roomType = Column(String(100), nullable=False)
    floor = Column(String(50), nullable=False, default="1st Floor")
    capacity = Column(Integer, nullable=False, default=1)
    occupied = Column(Integer, nullable=False, default=0)
    status = Column(String(50), nullable=False, default="Available")
class KitchenMealOrderModel(Base):
    __tablename__ = "kitchen_meal_orders"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    meal = Column(String(150), nullable=False)
    residents = Column(Integer, nullable=False, default=0)
    status = Column(String(50), nullable=False, default="Pending")


class KitchenDietaryProfileModel(Base):
    __tablename__ = "kitchen_dietary_profiles"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    resident_name = Column(String(150), nullable=False)
    diet_type = Column(String(100), nullable=False)
    is_active = Column(Integer, nullable=False, default=1)