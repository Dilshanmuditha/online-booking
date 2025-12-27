from pydantic import BaseModel
from datetime import date, time

class BookingCreate(BaseModel):
    customer_name: str
    phone: str
    date: date
    start_time: time

class BookingOut(BaseModel):
    id: int
    customer_name: str
    phone: str
    date: date
    start_time: time
    end_time: time

    class Config:
        from_attributes = True
