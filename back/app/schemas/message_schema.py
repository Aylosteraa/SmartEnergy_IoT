from pydantic import BaseModel
from datetime import datetime

class MessageCreate(BaseModel):
    user_id: int
    content: str
    is_warning: bool = False  
    is_blackout: bool = False 

class MessageResponse(BaseModel):
    id: int
    user_id: int
    content: str
    created_at: datetime
    is_warning: bool
    is_blackout: bool

    class Config:
        from_attributes = True

