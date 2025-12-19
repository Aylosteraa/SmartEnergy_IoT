from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.blackout_schema import BlackoutCreate, BlackoutResponse
from app.db.database import get_db
from app.repository.blackout_repo import get_blackouts_by_meter, create_blackout, delete_blackout, get_blackouts_today_by_meter
from app.repository.meter_repo import get_meter_by_id
from app.db.models import Blackout
from datetime import datetime, timedelta, timezone

router = APIRouter(
    prefix="/blackouts",
    tags=["Blackouts"]
)

@router.get("/{meter_id}", response_model=List[BlackoutResponse])
def get_blackouts(meter_id: int, db: Session = Depends(get_db)):
    blackouts = get_blackouts_by_meter(db, meter_id)
    if not blackouts:
        raise HTTPException(status_code=404, detail="No blackouts found for this meter")
    return blackouts

@router.post("/create", response_model=BlackoutResponse)
def create_blackout_by_id(blackout_data: BlackoutCreate, db: Session = Depends(get_db)):
    meter = get_meter_by_id(db, blackout_data.meter_id)
    if not meter:
        raise HTTPException(status_code=404, detail="Meter not found")

    blackout = Blackout(
        meter_id=blackout_data.meter_id,
        start_time=blackout_data.start_time,
        end_time=blackout_data.end_time,
    )
    return create_blackout(db, blackout)

@router.delete("/{blackout_id}", response_model=BlackoutResponse)
def delete_blackout_by_id(blackout_id: int, db: Session = Depends(get_db)):
    blackout = delete_blackout(db, blackout_id)
    if not blackout:
        raise HTTPException(status_code=404, detail="Blackout not found")
    return blackout

@router.get("/today/{meter_id}", response_model=List[BlackoutResponse])
def get_today_blackouts(meter_id: int, db: Session = Depends(get_db)):
    blackouts = get_blackouts_today_by_meter(db, meter_id)
    if not blackouts:
        raise HTTPException(status_code=404, detail="No blackouts found for today for this meter")

    shifted_blackouts = []
    for b in blackouts:
        shifted_blackouts.append(
            BlackoutResponse(
                id=b.id,
                meter_id=b.meter_id,
                start_time=b.start_time + timedelta(hours=3),
                end_time=b.end_time + timedelta(hours=3),
            )
        )
    return shifted_blackouts
