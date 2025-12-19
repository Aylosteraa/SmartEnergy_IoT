from sqlalchemy.orm import Session
from app.db import models
from sqlalchemy import func

def create_energy_record(db: Session, data: dict):
    record = models.EnergyReading(**data)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_total_energy_by_meter(db: Session, meter_id: int) -> float:
    return db.query(func.sum(models.EnergyReading.kWh))\
             .filter(models.EnergyReading.meter_id == meter_id)\
             .scalar()

def get_last_energy_record_time(db: Session, meter_id: int):
    last_record = db.query(models.EnergyReading).filter(
        models.EnergyReading.meter_id == meter_id
    ).order_by(models.EnergyReading.Datetime.desc()).first()
    if last_record:
        return last_record.Datetime
    return None

