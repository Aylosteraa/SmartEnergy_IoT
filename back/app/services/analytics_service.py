from sqlalchemy.orm import Session
from app.repository import analytics_repo
from app.schemas.analytics_schema import ChartPoint

def convert_to_chart(response):
    return [ChartPoint(label=str(r.label), value=float(r.value)) for r in response]

def get_usage_year(db: Session, meter_id: int):
    return convert_to_chart(analytics_repo.usage_year_by_month(db, meter_id))

def get_usage_month(db: Session, meter_id: int):
    return convert_to_chart(analytics_repo.usage_month_by_day(db, meter_id))

def get_usage_week(db: Session, meter_id: int):
    return convert_to_chart(analytics_repo.usage_week_by_day(db, meter_id))

def get_avg_by_month(db: Session, meter_id: int):
    return convert_to_chart(analytics_repo.avg_usage_by_month_all_time(db, meter_id))

def get_avg_by_hour(db: Session, meter_id: int):
    return convert_to_chart(analytics_repo.avg_usage_by_hour_last_month(db, meter_id))

def get_avg_day_of_week_last_year(db: Session, meter_id: int):
    return convert_to_chart(analytics_repo.avg_by_day_of_week_last_year(db, meter_id))

def get_usage_today_by_hour(db: Session, meter_id: int):
    values = [item.value for item in convert_to_chart(analytics_repo.usage_today_by_hour(db, meter_id))]
    sum_today = sum(values)
    return sum_today


def get_avg_with_extremes(data: list[ChartPoint]):
    if not data:
        return {"data": [], "min_label": None, "max_label": None}

    min_point = min(data, key=lambda p: p.value)
    max_point = max(data, key=lambda p: p.value)

    return {
        "data": data,
        "min_label": min_point.label,
        "max_label": max_point.label
    }

