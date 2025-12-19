from sqlalchemy.orm import Session
from app.repository import energy_repo
from datetime import datetime, timezone
from app.utils.local_memory_store import energy_memory_store, energy_limit_store
from app.db.models import EnergyReading

def add_energy(data: dict, db: Session):
    return energy_repo.create_energy_record(db, data)

def fetch_total_energy_for_meter(db: Session, meter_id: int):
    return energy_repo.get_total_energy_by_meter(db, meter_id)

def update_in_memory_energy(db: Session, meter_id: int, added_kwh: float) -> float:
    if meter_id not in energy_memory_store:
        db_total = energy_repo.get_total_energy_by_meter(db, meter_id)
        energy_memory_store[meter_id] = db_total or 0.0

    energy_memory_store[meter_id] += added_kwh
    return energy_memory_store[meter_id]

def store_energy_diff_to_db(db: Session, meter_id: int, old_total: float, new_total: float):
    diff_kwh = new_total - old_total
    now = datetime.now(timezone.utc)

    new_reading = EnergyReading(
        meter_id=meter_id,
        Datetime=now,
        kWh=diff_kwh,
        day_of_week=now.weekday(),
        is_weekend=int(now.weekday() in [5, 6]),
        temp_dry=0.0
    )

    db.add(new_reading)
    db.commit()

def check_energy_warning(meter_id: int, current_usage: float) -> bool | None:
    today_str = datetime.now().date().isoformat()

    if meter_id not in energy_limit_store or today_str not in energy_limit_store[meter_id]:
        return False

    limit = energy_limit_store[meter_id][today_str]
    now = datetime.now()
    hours_left = 23 - now.hour 
    # hours_left = 23 - 6

    # print(limit)
    # print(current_usage)

    thresholds = [
        (0.99, 1),
        (0.8, 3),
        (0.7, 6),
        (0.6, 12),
    ]

    for threshold, min_hours_left in thresholds:
        if current_usage > limit * threshold and hours_left >= min_hours_left:
            return True

    return False


