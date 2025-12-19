from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import SessionLocal
from app.schemas.meter_schema import AddMeterRequest, MeterResponse, CreateMeterRequest, UpdateSolarPanelRequest
from app.schemas.user_schema import UserIDResponse
from app.services.meter_service import attach_meter, fetch_user_meters, create_new_meter, get_meter_by_id, get_users_by_meter_id, update_meter_solar 
from app.routers.user_router import get_current_user
from app.db.database import get_db
from app.db.models import User
from typing import List
from app.utils.local_memory_store import emergency_shutdown_store
from app.repository.message_repo import create_shutdown_message

router = APIRouter(\
    prefix="/meters",
    tags=["Meters"]
    )

@router.post("/add", response_model=MeterResponse)
def add_meter(
    request: AddMeterRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return attach_meter(request.serial_number, db, current_user)

@router.get("/userlist", response_model=List[MeterResponse])
def list_user_meters(
    current_user: User = Depends(get_current_user)
):
    return fetch_user_meters(current_user)

@router.post("/create", response_model=MeterResponse)
def create_meter(
    request: CreateMeterRequest,
    db: Session = Depends(get_db),
):
    meter_data = request.model_dump()
    return create_new_meter(meter_data, db)

@router.get("/{meter_id}", response_model=MeterResponse)
def get_meter(
    meter_id: int,
    db: Session = Depends(get_db),
):
    return get_meter_by_id(meter_id, db)

@router.get("/{meter_id}/users", response_model=List[UserIDResponse])
def get_users_with_same_meter(meter_id: int, db: Session = Depends(get_db)):
    users = get_users_by_meter_id(db, meter_id)
    if not users:
        raise HTTPException(status_code=404, detail="No users found for this meter.")
    return [UserIDResponse(id=user.id) for user in users]

@router.patch("/{meter_id}/solar-panel", response_model=MeterResponse)
def update_solar_panel(meter_id: int, request: UpdateSolarPanelRequest, db: Session = Depends(get_db)):
    return update_meter_solar(db, meter_id, request.has_solar_panel)


@router.patch("/meters/{meter_id}/emergency-off", response_model=dict)
def enable_emergency_shutdown(meter_id: int, db: Session = Depends(get_db)):
    emergency_shutdown_store[meter_id] = 1
    create_shutdown_message(db, meter_id, is_shutdown=True)
    return {"status": "OFF"}

@router.patch("/meters/{meter_id}/emergency-on", response_model=dict)
def disable_emergency_shutdown(meter_id: int, db: Session = Depends(get_db)):
    emergency_shutdown_store[meter_id] = 0
    create_shutdown_message(db, meter_id, is_shutdown=False)
    return {"status": "ON"}
