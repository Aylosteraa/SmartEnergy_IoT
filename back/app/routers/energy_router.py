from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.energy_schema import EnergyCreateRequest, EnergyResponse, AddEnergyRequest
from app.services.energy_service import add_energy, fetch_total_energy_for_meter, update_in_memory_energy, store_energy_diff_to_db 
from app.db.database import get_db
from typing import List
from app.utils.local_memory_store import energy_memory_store, energy_today_store, energy_limit_store, emergency_shutdown_store
from app.repository import energy_repo, recomendation_repo, message_repo
from app.services import analytics_service
from app.services import energy_service
from datetime import datetime, timedelta

router = APIRouter(
    prefix="/energy",
    tags=["Energy"]
)

@router.post("/add", response_model=EnergyResponse)
def add_energy_record(request: EnergyCreateRequest, db: Session = Depends(get_db)):
    return add_energy(request.model_dump(), db)

@router.get("/total/{meter_id}", response_model=dict)
def get_total_energy_for_meter(meter_id: int, db: Session = Depends(get_db)):
    total = fetch_total_energy_for_meter(db, meter_id)
    return {"total_kWh": total or 0.0}

@router.post("/increment/{meter_id}", response_model=dict)
def increment_energy(meter_id: int, db: Session = Depends(get_db)):
    added_kWh = 0.01
    
    if emergency_shutdown_store[meter_id] == 1:
        return {"total_kWh": energy_memory_store.get(meter_id, 0.0), "warning": "OFF"}
    
    total = update_in_memory_energy(db, meter_id, added_kWh)
    today_str = datetime.now().date().isoformat()
    energy_today_store[meter_id][today_str] += added_kWh

    last_record_time = energy_repo.get_last_energy_record_time(db, meter_id)
    if last_record_time is None or (datetime.now() - last_record_time) > timedelta(hours=1):
        new_total = energy_memory_store[meter_id]
        old_total = energy_repo.get_total_energy_by_meter(db, meter_id) or 0.0
        store_energy_diff_to_db(db, meter_id, old_total, new_total)

    warning = energy_service.check_energy_warning(meter_id, energy_today_store[meter_id][today_str])
    if warning:
        warning_text = recomendation_repo.generate_today_energy_recommendation(db, meter_id)
        message_repo.create_warning_messages_if_needed(db, meter_id, warning_text)

    message_repo.create_blackout_warnings_if_needed(db)
        
    return {"total_kWh": total}

@router.post("/save/{meter_id}", response_model=dict)
def save_energy_diff(meter_id: int, db: Session = Depends(get_db)):
    if meter_id not in energy_memory_store:
        return {"error": "No in-memory value found."}

    new_total = energy_memory_store[meter_id]
    old_total = energy_repo.get_total_energy_by_meter(db, meter_id) or 0.0

    store_energy_diff_to_db(db, meter_id, old_total, new_total)
    return {"status": "saved", "diff_kWh": new_total - old_total, "total_kWh": new_total}

