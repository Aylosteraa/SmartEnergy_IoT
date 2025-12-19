from datetime import datetime
import csv

def get_weekday_occurrence_in_month(date: datetime) -> int:
    
    weekday = date.weekday()  

    count = 0
    for day in range(1, date.day + 1):
        d = datetime(date.year, date.month, day)
        if d.weekday() == weekday:
            count += 1
    return count

def find_matching_date_in_file(file_path: str, target_date: datetime, source_year: int = 2021) -> datetime:
    
    target_weekday = target_date.weekday()
    target_occurrence = get_weekday_occurrence_in_month(target_date)
    target_month = target_date.month
    target_hour = target_date.hour
    target_minute = target_date.minute

    with open(file_path, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            dt = datetime.strptime(row['Datetime'], "%m/%d/%Y %H:%M")
            if (
                dt.year == source_year and
                dt.month == target_month and
                dt.weekday() == target_weekday and
                dt.hour == target_hour and
                dt.minute == target_minute and
                get_weekday_occurrence_in_month(dt) == target_occurrence
            ):
                return dt

    return None


