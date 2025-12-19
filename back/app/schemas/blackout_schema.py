from pydantic import BaseModel
from datetime import datetime

class BlackoutBase(BaseModel):
    meter_id: int
    start_time: datetime
    end_time: datetime

class BlackoutCreate(BlackoutBase):
    pass

class BlackoutResponse(BlackoutBase):
    id: int

    class Config:
        from_attributes = True
