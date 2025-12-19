from sqlalchemy.orm import Session
from datetime import datetime, date
from typing import List, Optional
from app.db.models import Blackout, Meter

def get_blackouts_by_meter(db: Session, meter_id: int) -> List[Blackout]:
    return db.query(Blackout).filter(Blackout.meter_id == meter_id).all()

def create_blackout(db: Session, blackout: Blackout) -> Blackout:
    db.add(blackout)
    db.commit()
    db.refresh(blackout)
    return blackout

def delete_blackout(db: Session, blackout_id: int) -> Optional[Blackout]:
    blackout = db.query(Blackout).filter(Blackout.id == blackout_id).first()
    if blackout:
        db.delete(blackout)
        db.commit()
    return blackout

def get_blackouts_today_by_meter(db: Session, meter_id: int) -> List[Blackout]:
    today = date.today()
    return db.query(Blackout).filter(
        Blackout.meter_id == meter_id,
        Blackout.start_time >= datetime.combine(today, datetime.min.time()),
        Blackout.start_time <= datetime.combine(today, datetime.max.time())
    ).all()

