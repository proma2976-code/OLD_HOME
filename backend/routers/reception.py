from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models import (
    ReceptionDocumentModel,
    ReceptionAssessmentModel,
    AdmissionModel,
    VisitorModel,
    RoomModel,
)
from schemas import (
    ReceptionDocumentCreate,
    ReceptionDocumentUpdate,
    ReceptionDocumentOut,
    ReceptionAssessmentCreate,
    ReceptionAssessmentUpdate,
    ReceptionAssessmentOut,
    AdmissionCreate,
    AdmissionOut,
    VisitorUpdate,
    VisitorOut,
    RoomOut,
)

router = APIRouter(prefix="/api/reception", tags=["Reception"])

ALLOWED_VISIT_SLOTS = [
    "10:00 AM - 12:00 PM",
    "04:00 PM - 06:00 PM",
]


@router.get("/documents", response_model=List[ReceptionDocumentOut])
def get_documents(db: Session = Depends(get_db)):
    return db.query(ReceptionDocumentModel).order_by(ReceptionDocumentModel.id.desc()).all()


@router.post("/documents", response_model=ReceptionDocumentOut)
def create_document(payload: ReceptionDocumentCreate, db: Session = Depends(get_db)):
    doc = ReceptionDocumentModel(**payload.model_dump())
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc


@router.patch("/documents/{doc_id}", response_model=ReceptionDocumentOut)
def update_document(doc_id: int, payload: ReceptionDocumentUpdate, db: Session = Depends(get_db)):
    doc = db.query(ReceptionDocumentModel).filter(ReceptionDocumentModel.id == doc_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    if payload.status is not None:
        doc.status = payload.status
    if payload.date is not None:
        doc.date = payload.date
    db.commit()
    db.refresh(doc)
    return doc


@router.get("/assessments", response_model=List[ReceptionAssessmentOut])
def get_assessments(db: Session = Depends(get_db)):
    return db.query(ReceptionAssessmentModel).order_by(ReceptionAssessmentModel.id.desc()).all()


@router.post("/assessments", response_model=ReceptionAssessmentOut)
def create_assessment(payload: ReceptionAssessmentCreate, db: Session = Depends(get_db)):
    assessment = ReceptionAssessmentModel(**payload.model_dump())
    db.add(assessment)
    db.commit()
    db.refresh(assessment)
    return assessment


@router.patch("/assessments/{assessment_id}", response_model=ReceptionAssessmentOut)
def update_assessment(assessment_id: int, payload: ReceptionAssessmentUpdate, db: Session = Depends(get_db)):
    assessment = db.query(ReceptionAssessmentModel).filter(ReceptionAssessmentModel.id == assessment_id).first()
    if not assessment:
        raise HTTPException(status_code=404, detail="Assessment not found")
    if payload.result is not None:
        assessment.result = payload.result
    if payload.notes is not None:
        assessment.notes = payload.notes
    db.commit()
    db.refresh(assessment)
    return assessment


@router.get("/admissions", response_model=List[AdmissionOut])
def get_admissions(db: Session = Depends(get_db)):
    return db.query(AdmissionModel).order_by(AdmissionModel.id.desc()).all()


@router.post("/admissions", response_model=AdmissionOut)
def create_admission(payload: AdmissionCreate, db: Session = Depends(get_db)):
    count = db.query(AdmissionModel).count() + 1
    app_id = f"ADM-{count:03d}"
    admission = AdmissionModel(applicationId=app_id, **payload.model_dump())
    db.add(admission)
    db.commit()
    db.refresh(admission)
    return admission


@router.get("/visit-slots")
def get_visit_slots():
    return {"slots": ALLOWED_VISIT_SLOTS}


@router.get("/visits", response_model=List[VisitorOut])
def get_visits(db: Session = Depends(get_db)):
    return db.query(VisitorModel).order_by(VisitorModel.id.desc()).all()


@router.patch("/visits/{visit_id}", response_model=VisitorOut)
def update_visit(visit_id: int, payload: VisitorUpdate, db: Session = Depends(get_db)):
    visit = db.query(VisitorModel).filter(VisitorModel.id == visit_id).first()
    if not visit:
        raise HTTPException(status_code=404, detail="Visit request not found")
    if payload.visitTime is not None:
        if payload.visitTime not in ALLOWED_VISIT_SLOTS:
            raise HTTPException(
                status_code=400,
                detail=f"Visit time must be one of the fixed slots: {', '.join(ALLOWED_VISIT_SLOTS)}",
            )
        visit.visitTime = payload.visitTime
    if payload.visitDate is not None:
        visit.visitDate = payload.visitDate
    if payload.status is not None:
        visit.status = payload.status
    db.commit()
    db.refresh(visit)
    return visit


@router.get("/rooms", response_model=List[RoomOut])
def get_rooms(db: Session = Depends(get_db)):
    return db.query(RoomModel).all()
