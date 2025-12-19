import csv
from datetime import datetime
from app.db.models import EnergyReading
from app.utils.get_date import find_matching_date_in_file 

def safe_float(val):
    try:
        return float(val) if val not in [None, '', 'nan', 'NaN', 'null'] else None
    except ValueError:
        return None

def safe_int(val):
    try:
        return int(val) if val not in [None, '', 'nan', 'NaN', 'null'] else None
    except ValueError:
        return None

def import_energy_readings_for_meter(meter_id: int, db, input_file: str):
    today = datetime.today().replace(minute=0, second=0, microsecond=0)
    # source_align_date = find_matching_date_in_file(input_file, today, 2021)
    source_align_date = datetime.strptime(
        "12/18/2020 18:00",
        "%m/%d/%Y %H:%M"
    )
    target_align_date = today

    with open(input_file, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = list(reader)

    source_index = None
    for idx, row in enumerate(data):
        dt = datetime.strptime(row['Datetime'], "%m/%d/%Y %H:%M")
        if dt == source_align_date:
            source_index = idx
            break

    if source_index is None:
        raise Exception("Date not found")

    delta = target_align_date - source_align_date
    inserted_count = 0

    for row in data:
        old_dt = datetime.strptime(row['Datetime'], "%m/%d/%Y %H:%M")
        new_dt = old_dt + delta

        if new_dt > target_align_date:
            break

        reading = EnergyReading(
            meter_id=meter_id,
            Datetime=new_dt,
            kWh=safe_float(row['kWh']),
            day_of_week=safe_int(row['day_of_week']),
            is_weekend=safe_int(row['is_weekend']),
            temp_dry=safe_float(row['temp_dry']),
        )
        db.add(reading)
        inserted_count += 1

    db.commit()
    print(f"{inserted_count} added records to meter ID={meter_id}")
