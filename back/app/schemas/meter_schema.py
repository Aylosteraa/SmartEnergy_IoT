from pydantic import BaseModel
from typing import Optional

class MeterBase(BaseModel):
    id: int
    serial_number: str
    district: str
    area: str
    city: str
    street: str
    house_num: str
    appartment_num: Optional[str] = None
    has_solar_panel: bool = False  

class MeterResponse(MeterBase):
    class Config:
        from_attributes = True

class AddMeterRequest(BaseModel):
    serial_number: str

class CreateMeterRequest(BaseModel):
    serial_number: str
    district: str
    area: str
    city: str
    street: str
    house_num: str
    appartment_num: Optional[str] = None
    has_solar_panel: bool = False  

class UpdateSolarPanelRequest(BaseModel):
    has_solar_panel: bool

