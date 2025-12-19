from sqlalchemy.orm import Session
from sqlalchemy import extract, func
from datetime import datetime, timedelta
from app.db.models import EnergyReading

def _grouped_query(db: Session, meter_id: int, date_from: datetime, extract_field: str):
    return db.query(
        extract(extract_field, EnergyReading.Datetime).label("label"),
        func.sum(EnergyReading.kWh).label("value")
    ).filter(
        EnergyReading.meter_id == meter_id,
        EnergyReading.Datetime >= date_from
    ).group_by("label").order_by("label").all()

def _avg_grouped_query(db: Session, meter_id: int, extract_field: str, period_start: datetime = None):
    query = db.query(
        extract(extract_field, EnergyReading.Datetime).label("label"),
        func.avg(EnergyReading.kWh).label("value")
    ).filter(EnergyReading.meter_id == meter_id)
    
    if period_start:
        query = query.filter(EnergyReading.Datetime >= period_start)

    return query.group_by("label").order_by("label").all()

def usage_year_by_month(db: Session, meter_id: int):
    start = datetime.today().replace(day=1) - timedelta(days=365)
    return _grouped_query(db, meter_id, start, "month")

def usage_month_by_day(db: Session, meter_id: int):
    start = datetime.today() - timedelta(days=30)
    return _grouped_query(db, meter_id, start, "day")

def usage_week_by_day(db: Session, meter_id: int):
    start = datetime.today() - timedelta(days=7)
    return db.query(
        func.date(EnergyReading.Datetime).label("label"),
        func.sum(EnergyReading.kWh).label("value")
    ).filter(
        EnergyReading.meter_id == meter_id,
        EnergyReading.Datetime >= start
    ).group_by(func.date(EnergyReading.Datetime)).order_by(func.date(EnergyReading.Datetime)).all()


def avg_usage_by_month_all_time(db: Session, meter_id: int):
    subquery = db.query(
        extract('year', EnergyReading.Datetime).label("year"),
        extract('month', EnergyReading.Datetime).label("month"),
        func.sum(EnergyReading.kWh).label("monthly_total")
    ).filter(
        EnergyReading.meter_id == meter_id
    ).group_by("year", "month").subquery()

    result = db.query(
        subquery.c.month.label("label"),
        func.avg(subquery.c.monthly_total).label("value")
    ).group_by(subquery.c.month).order_by(subquery.c.month).all()

    return result

def avg_usage_by_hour_last_month(db: Session, meter_id: int):
    start = datetime.today() - timedelta(days=30)
    return _avg_grouped_query(db, meter_id, "hour", period_start=start)


def avg_by_day_of_week_last_year(db: Session, meter_id: int):
    start = datetime.today() - timedelta(days=365)

    subquery = db.query(
        func.date(EnergyReading.Datetime).label("day"),
        func.sum(EnergyReading.kWh).label("total_kWh")
    ).filter(
        EnergyReading.meter_id == meter_id,
        EnergyReading.Datetime >= start
    ).group_by(func.date(EnergyReading.Datetime)).subquery()

    result = db.query(
        extract('dow', subquery.c.day).label("label"),
        func.avg(subquery.c.total_kWh).label("value")
    ).group_by("label").order_by("label").all()

    return result

def usage_today_by_hour(db: Session, meter_id: int):
    now = datetime.today()
    start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    current_hour = now.replace(minute=0, second=0, microsecond=0)

    return db.query(
        extract('hour', EnergyReading.Datetime).label("label"),
        func.sum(EnergyReading.kWh).label("value")
    ).filter(
        EnergyReading.meter_id == meter_id,
        EnergyReading.Datetime >= start_of_day,
        EnergyReading.Datetime < current_hour
    ).group_by("label").order_by("label").all()


def get_two_periods_grouped_by(
    db: Session,
    meter_id: int,
    current_start: datetime,
    previous_start: datetime,
    extract_field: str
):
    current = db.query(
        extract(extract_field, EnergyReading.Datetime).label("label"),
        func.sum(EnergyReading.kWh).label("value")
    ).filter(
        EnergyReading.meter_id == meter_id,
        EnergyReading.Datetime >= current_start
    ).group_by("label").order_by("label").all()

    previous = db.query(
        extract(extract_field, EnergyReading.Datetime).label("label"),
        func.sum(EnergyReading.kWh).label("value")
    ).filter(
        EnergyReading.meter_id == meter_id,
        EnergyReading.Datetime >= previous_start,
        EnergyReading.Datetime < current_start
    ).group_by("label").order_by("label").all()

    return current, previous


def get_weekly_comparison(db: Session, meter_id: int):
    today = datetime.today()
    current_start = today - timedelta(days=7)
    previous_start = today - timedelta(days=14)

    current = db.query(
        func.date(EnergyReading.Datetime).label("label"),
        func.sum(EnergyReading.kWh).label("value")
    ).filter(
        EnergyReading.meter_id == meter_id,
        EnergyReading.Datetime >= current_start
    ).group_by(func.date(EnergyReading.Datetime)).order_by(func.date(EnergyReading.Datetime)).all()

    previous = db.query(
        func.date(EnergyReading.Datetime).label("label"),
        func.sum(EnergyReading.kWh).label("value")
    ).filter(
        EnergyReading.meter_id == meter_id,
        EnergyReading.Datetime >= previous_start,
        EnergyReading.Datetime < current_start
    ).group_by(func.date(EnergyReading.Datetime)).order_by(func.date(EnergyReading.Datetime)).all()

    return current, previous

    