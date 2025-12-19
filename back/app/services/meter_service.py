from sqlalchemy.orm import Session
from app.db.models import User, Meter
from app.repository import meter_repo
from fastapi import HTTPException
from app.utils.write_to_db import import_energy_readings_for_meter

def attach_meter(serial_number: str, db: Session, user: User):
    return meter_repo.attach_existing_meter_to_user(db, user, serial_number)

def fetch_user_meters(user: User):
    return meter_repo.get_meters_for_user(user)

def create_new_meter(data: dict, db: Session) -> Meter:
    new_meter = meter_repo.create_meter(db, data)
    
    import_energy_readings_for_meter(
        meter_id=new_meter.id,
        db=db,
        input_file="./app/data/weather-energy-data-update.csv" 
    )

    return new_meter

def get_meter_by_id(meter_id: int, db: Session):
    return meter_repo.get_meter_by_id(db, meter_id)

def get_users_by_meter_id(db: Session, meter_id: int):
    return meter_repo.get_users_by_meter(db, meter_id)

def update_meter_solar(db: Session, meter_id: int, has_solar_panel: bool):
   return meter_repo.update_solar_panel_status(db, meter_id, has_solar_panel)


