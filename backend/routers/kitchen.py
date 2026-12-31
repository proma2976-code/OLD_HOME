from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import get_db
from models import KitchenDietaryProfileModel, KitchenMealOrderModel

router = APIRouter(prefix="/api/kitchen", tags=["Kitchen Dashboard"])


class MealOrderCreate(BaseModel):
    meal: str
    residents: int
    status: str = "Pending"


class MealOrderStatusUpdate(BaseModel):
    status: str


def _seed_meals_if_empty(db: Session) -> None:
    if db.query(KitchenMealOrderModel).count() == 0:
        db.add_all([
            KitchenMealOrderModel(meal="Breakfast - Oats & Fruit", residents=24, status="Preparing"),
            KitchenMealOrderModel(meal="Lunch - Soft Rice & Fish", residents=30, status="Pending"),
        ])
        db.commit()


@router.get("/overview")
def get_kitchen_overview(db: Session = Depends(get_db)):
    _seed_meals_if_empty(db)
    orders = db.query(KitchenMealOrderModel).order_by(KitchenMealOrderModel.id.asc()).all()
    active_dietary_count = (
        db.query(KitchenDietaryProfileModel)
        .filter(KitchenDietaryProfileModel.is_active == 1)
        .count()
    )
    return {
        "active_dietary_count": active_dietary_count,
        "meal_orders": [
            {
                "id": o.id,
                "meal": o.meal,
                "residents": o.residents,
                "status": o.status,
            }
            for o in orders
        ],
    }


@router.post("/orders", status_code=201)
def create_meal_order(payload: MealOrderCreate, db: Session = Depends(get_db)):
    order = KitchenMealOrderModel(
        meal=payload.meal,
        residents=payload.residents,
        status=payload.status,
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return {
        "id": order.id,
        "meal": order.meal,
        "residents": order.residents,
        "status": order.status,
    }


@router.patch("/orders/{order_id}")
def update_meal_order_status(
    order_id: int,
    payload: MealOrderStatusUpdate,
    db: Session = Depends(get_db),
):
    order = db.query(KitchenMealOrderModel).filter(KitchenMealOrderModel.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Meal order not found")
    order.status = payload.status
    db.commit()
    db.refresh(order)
    return {
        "id": order.id,
        "meal": order.meal,
        "residents": order.residents,
        "status": order.status,
    }