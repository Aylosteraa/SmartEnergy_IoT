from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.db import models
from typing import List

def get_meter_by_serial(db: Session, serial_number: str):
    return db.query(models.Meter).filter(models.Meter.serial_number == serial_number).first()

def attach_existing_meter_to_user(db: Session, user: models.User, serial_number: str):
    meter = db.query(models.Meter).filter(models.Meter.serial_number == serial_number).first()
    if not meter:
        raise HTTPException(status_code=404, detail="Лічильник не знайдено")

    if meter in user.meters:
        raise HTTPException(status_code=400, detail="Лічильник уже додано")

    user.meters.append(meter)
    db.commit()
    db.refresh(meter)
    return meter

def get_meters_for_user(user: models.User):
    return user.meters

def create_meter(db: Session, meter_data: dict):
    if db.query(models.Meter).filter(models.Meter.serial_number == meter_data["serial_number"]).first():
        raise HTTPException(status_code=400, detail="Такий лічильник вже існує")

    new_meter = models.Meter(**meter_data)
    db.add(new_meter)
    db.commit()
    db.refresh(new_meter)
    return new_meter

def get_meter_by_id(db: Session, meter_id: int):
    meter = db.query(models.Meter).filter(models.Meter.id == meter_id).first()
    if not meter:
        raise HTTPException(status_code=404, detail="Лічильник не знайдено")
    return meter

def get_users_by_meter(db: Session, meter_id: int) -> List[models.User]:
    return (
        db.query(models.User)
        .join(models.user_meters, models.User.id == models.user_meters.c.user_id)
        .filter(models.user_meters.c.meter_id == meter_id)
        .all()
    )

def update_solar_panel_status(db: Session, meter_id: int, has_solar_panel: bool):
    meter = db.query(models.Meter).filter(models.Meter.id == meter_id).first()
    if not meter:
        raise HTTPException(status_code=404, detail="Лічильник не знайдено")
    meter.has_solar_panel = has_solar_panel
    db.commit()
    db.refresh(meter)
    return meter
