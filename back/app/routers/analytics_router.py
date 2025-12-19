from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services import analytics_service
from app.schemas.analytics_schema import AnalyticsResponse
from datetime import datetime
from app.utils.predictions import generate_future_features_to_month_end
from app.utils.local_memory_store import energy_limit_store, energy_today_store 
from datetime import datetime, timedelta
from app.schemas.analytics_schema import ChartPoint
from app.repository.analytics_repo import (
    get_two_periods_grouped_by,
    get_weekly_comparison
)

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"])

@router.get("/year", response_model=AnalyticsResponse)
def usage_year(meter_id: int = Query(...), db: Session = Depends(get_db)):
    return {"data": analytics_service.get_usage_year(db, meter_id)}

@router.get("/month", response_model=AnalyticsResponse)
def usage_month(meter_id: int = Query(...), db: Session = Depends(get_db)):
    return {"data": analytics_service.get_usage_month(db, meter_id)}

@router.get("/week", response_model=AnalyticsResponse)
def usage_week(meter_id: int = Query(...), db: Session = Depends(get_db)):
    return {"data": analytics_service.get_usage_week(db, meter_id)}

@router.get("/avg/year", response_model=AnalyticsResponse)
def avg_by_month(db: Session = Depends(get_db), meter_id: int = Query(...)):
    return {"data": analytics_service.get_avg_by_month(db, meter_id)}

@router.get("/avg/hour")
def avg_by_hour(db: Session = Depends(get_db), meter_id: int = Query(...)):
    data = analytics_service.get_avg_by_hour(db, meter_id)
    max_min = analytics_service.get_avg_with_extremes(data)
    message = f"Найбільше навантаження на електромережу припадає на {max_min['max_label']}:00. " \
    f"Краще уникнути використання великої кількості електроенергії у той час та перенести завдання на {max_min['min_label']}:00"
    return {
        "data": data,
        "message": message,
    }

@router.get("/avg/day_of_week")
def avg_day_of_week_last_year(db: Session = Depends(get_db), meter_id: int = Query(...)):
    data = analytics_service.get_avg_day_of_week_last_year(db, meter_id)
    day_of_week = ["Понеділок", "Вівторок", "Середа", "Четвер", "П'ятниця", "Субота", "Неділя"]
    max_min = analytics_service.get_avg_with_extremes(data)
    message = f"Найбільше навантаження на електромережу припадає на {day_of_week[int(max_min['max_label'])]}. " \
    f"Краще уникнути використання великої кількості електроенергії у той час та перенести завдання на {day_of_week[int(max_min['min_label'])]}."
    return {
        "data": data,
        "message": message,
    }

@router.get("/forecast", response_model=dict)
def forecast_energy(meter_id: int = Query(...), db: Session = Depends(get_db)):
    tempreture = 4
    month_usage = analytics_service.get_usage_month(db, meter_id)
    month_values = [item.value for item in month_usage]
    avg_month = sum(month_values) / len(month_values)
    week_values = [item.value for item in analytics_service.get_usage_week(db, meter_id)]
    avg_week = sum(week_values) / len(week_values) if week_values else 1
    daily = generate_future_features_to_month_end(datetime.now(), tempreture, avg_month, avg_week)
    
    today_usage = analytics_service.get_usage_today_by_hour(db, meter_id)
    today_str = datetime.now().date().isoformat()
    energy_today_store[meter_id][today_str] = today_usage
    today_usage += daily.iloc[0]["kWh_pred"]
    energy_limit_store[meter_id][today_str] = today_usage
    
    
    filtered = sum([item.value for item in month_usage if int(item.label) <= datetime.today().day])
    summary = filtered + daily["kWh_pred"].sum()    
    return {"records": daily.to_dict(orient="records"), "today": today_usage, "month_forecast": summary}



def convert(result):
    return [ChartPoint(label=str(r.label), value=float(r.value)) for r in result]


@router.get("/compare/year")
def compare_year(db: Session = Depends(get_db), meter_id: int = Query(...)):
    today = datetime.today().replace(day=1)
    current_start = today - timedelta(days=365)
    previous_start = today - timedelta(days=730)

    current, previous = get_two_periods_grouped_by(db, meter_id, current_start, previous_start, "month")

    return {
        "current": convert(current),
        "previous": convert(previous)
    }


@router.get("/compare/month")
def compare_month(db: Session = Depends(get_db), meter_id: int = Query(...)):
    today = datetime.today()
    current_start = today - timedelta(days=30)
    previous_start = today - timedelta(days=60)

    current, previous = get_two_periods_grouped_by(db, meter_id, current_start, previous_start, "day")

    return {
        "current": convert(current),
        "previous": convert(previous)
    }


@router.get("/compare/week")
def compare_week(db: Session = Depends(get_db), meter_id: int = Query(...)):
    current, previous = get_weekly_comparison(db, meter_id)

    return {
        "current": convert(current),
        "previous": convert(previous)
    }

