from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class EnergyCreateRequest(BaseModel):
    meter_id: int
    Datetime: datetime
    kWh: float
    day_of_week: Optional[int] = None
    is_weekend: Optional[int] = None
    temp_dry: Optional[float] = None

class EnergyResponse(BaseModel):
    id: int
    meter_id: int
    Datetime: datetime
    kWh: float
    day_of_week: Optional[int] = None
    is_weekend: Optional[int] = None
    temp_dry: Optional[float] = None

    class Config:
        from_attributes = True  

class AddEnergyRequest(BaseModel):
    added_kWh: float
