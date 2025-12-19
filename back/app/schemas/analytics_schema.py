from pydantic import BaseModel
from typing import List

class ChartPoint(BaseModel):
    label: str 
    value: float

class AnalyticsResponse(BaseModel):
    data: List[ChartPoint]
