from datetime import datetime
from typing import List
from sqlalchemy.orm import Session
from app.utils.classifier import classify_levels
from app.repository import analytics_repo
from app.services.analytics_service import convert_to_chart
import random

postponable_tasks = [
    "прання",
    "зарядження електромобіля",
    "використання сушарки",
    "використання праски",
    "використання пилососа"
]

shiftable_today_tasks = [
    ["використання обігрівача",  "використання кондиціонера"],
    "користування бойлером",
    "зарядження телефону",
    "користування посудомийною машини"
]

def seasonal_first_task(tasks: list) -> list:
    month = datetime.now().month
    if month in [10, 11, 12, 1, 2, 3, 4]:
        first = tasks[0][0]
    else:
        first = tasks[0][1]
    return [first] + tasks[1:]

def get_current_tariff(hour: int) -> str:
    return "night" if hour < 7 or hour >= 23 else "day"


def generate_today_energy_recommendation(db: Session, meter_id: int) -> List[str]:
    now = datetime.now()
    today_dow = now.weekday()  
    current_hour = now.hour
    shiftable_tasks = seasonal_first_task(shiftable_today_tasks) 

    dow_data = convert_to_chart(analytics_repo.avg_by_day_of_week_last_year(db, meter_id))
    hour_data = convert_to_chart(analytics_repo.avg_usage_by_hour_last_month(db, meter_id))

    dow_levels = classify_levels(dow_data, 7)
    hour_levels = classify_levels(hour_data, 24)
    low_dow_keys = [k for k, v in dow_levels.items() if v in ["low", "too low"]]
    low_hour_keys = [k for k, v in hour_levels.items() if v in ["low", "too low"]]

    dow_names = ["понеділок", "вівторок", "середа", "четвер", "п’ятниця", "субота", "неділя"]

    dow_level = dow_levels.get(str(today_dow))
    hour_level = hour_levels.get(str(current_hour))

    random_dow = random.sample(low_dow_keys, k=2) if low_dow_keys else None
    random_hour = random.sample(low_hour_keys, k=2) if low_hour_keys else None
    random_postponable_tasks = random.sample(postponable_tasks, k=1)
    random_shiftable_today_tasks = random.sample(shiftable_tasks, k=1)

    # dow_level = "average"
    # hour_level = "hight"

    messages = ""

    if dow_level in ["hight", "too hight"]:
        messages += (
            f"{dow_names[today_dow].capitalize()} — день з високим рівнем споживання. "
            f"Рекомендується перенести {random_postponable_tasks[0]} на кращі дні: {dow_names[int(random_dow[0])]} або {dow_names[int(random_dow[1])]}."
        )

    elif dow_level in ["too low"]:
        random_tasks = " і ".join(random.sample(postponable_tasks, k=2))
        messages += (
            f"Сьогодні — день з мінімальним навантаженням на мережу. "
            f"Рекомендуємо скористатися цим і виконати такі енергоємні завдання, як {random_tasks}."
        )

    elif dow_level == "average" and hour_level in ["hight", "too hight"]:
        messages += (
            f"В середньому о {current_hour}:00 в {dow_names[today_dow]} у вас великі енерговитрати."
            f"Краще уникати {random_shiftable_today_tasks[0]} у цей час. Рекомендуємо перенести енерговитратні завдання на {random_hour[0]}:00"
        )

    else:

        random_tasks = " чи ".join(random.sample(shiftable_tasks, k=2))
        current_tariff = get_current_tariff(current_hour)

        if current_tariff == "night":
            messages += (
                f"Сьогодні спостерігається високий рівень енергоспоживання, але діє нічний тариф. "
                f"Це ідеальний момент для виконання таких енергоємних завдань, як {random_tasks}, за зниженою ціною."
            )
        else:
            messages += (
                f"Сьогодні спостерігається високий рівень енергоспоживання. "
                f"Рекомендуємо виконати такі енергоємні завдання, як {random_tasks}, скориставшись нічним тарифом, задля заощадження коштів."
            )

    return messages
