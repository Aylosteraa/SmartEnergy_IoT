import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from lightgbm import LGBMRegressor
import joblib

df = pd.read_csv("./app/data/weather-energy-data-update.csv")
df['Datetime'] = pd.to_datetime(df['Datetime'])
df = df.dropna(subset=['kWh', 'temp_dry'])

df['month'] = df['Datetime'].dt.month
df['day'] = df['Datetime'].dt.day
df['hour'] = df['Datetime'].dt.hour
df['day_of_week'] = df['Datetime'].dt.dayofweek
df['is_weekend'] = df['day_of_week'] >= 5

df = df.set_index('Datetime').sort_index()
df['lag_30d'] = df['kWh'].shift(24 * 30)  
df['rolling_7d'] = df['kWh'].rolling(window=24 * 7).mean()  

features = ['month', 'day', 'hour', 'day_of_week', 'is_weekend', 'temp_dry', 'lag_30d', 'rolling_7d']
df = df.dropna(subset=features + ['kWh'])

X = df[features].copy()
X['Datetime'] = df.index  
y = df['kWh']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

X_train_model = X_train.drop(columns='Datetime')
X_test_model = X_test.drop(columns='Datetime')

model = LGBMRegressor(random_state=42)
model.fit(X_train_model, y_train)

y_pred = model.predict(X_test_model)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

X_test_with_dt = X_test.copy()
X_test_with_dt['kWh_pred'] = y_pred
X_test_with_dt['date'] = X_test_with_dt['Datetime'].dt.date

daily_prediction = X_test_with_dt.groupby('date')['kWh_pred'].sum().reset_index()
daily_prediction.rename(columns={'kWh_pred': 'daily_kWh_pred'}, inplace=True)

actual = X_test_with_dt.copy()
actual['kWh'] = y_test.values
actual['date'] = actual['Datetime'].dt.date
daily_actual = actual.groupby('date')['kWh'].sum().reset_index()
daily_actual.rename(columns={'kWh': 'daily_kWh_actual'}, inplace=True)

daily_comparison = pd.merge(daily_prediction, daily_actual, on='date')
daily_comparison['daily_error'] = abs(daily_comparison['daily_kWh_actual'] - daily_comparison['daily_kWh_pred'])

daily_rmse = np.sqrt(mean_squared_error(
    daily_comparison['daily_kWh_actual'],
    daily_comparison['daily_kWh_pred']
))

joblib.dump(model, './app/models/lgbm_model.pkl')
