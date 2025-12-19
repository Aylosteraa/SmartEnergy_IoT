import joblib
import pandas as pd
from datetime import datetime, timedelta
from calendar import monthrange

model = joblib.load('./app/models/lgbm_model.pkl')

def generate_future_features_to_month_end(start_date, tempreture, avg_month, avg_week):
    features = ['month', 'day', 'hour', 'day_of_week', 'is_weekend', 'temp_dry', 'lag_30d', 'rolling_7d']
    year = start_date.year
    month = start_date.month
    last_day = monthrange(year, month)[1]
    end_date = datetime(year, month, last_day, 23)
    hours = int((end_date - start_date).total_seconds() // 3600) + 1

    datetimes = [start_date + timedelta(hours=i) for i in range(hours)]
    df = pd.DataFrame({'Datetime': datetimes})
    df['month'] = df['Datetime'].dt.month
    df['day'] = df['Datetime'].dt.day
    df['hour'] = df['Datetime'].dt.hour
    df['day_of_week'] = df['Datetime'].dt.dayofweek
    df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)

    df['temp_dry'] = tempreture
    df['lag_30d'] = avg_month 
    df['rolling_7d'] = avg_week

    df['kWh_pred'] = model.predict(df[features])
    df['date'] = df['Datetime'].dt.date
    future_daily = df.groupby('date')['kWh_pred'].sum().reset_index()
    return future_daily

# print(generate_future_features_to_month_end(datetime.now()))






    