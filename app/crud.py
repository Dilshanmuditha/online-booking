from sqlalchemy.orm import Session
from datetime import time, timedelta, datetime
from .models import Booking

OPEN_TIME = 10
CLOSE_TIME = 22

def generate_slots():
    slots = []
    for hour in range(OPEN_TIME, CLOSE_TIME):
        slots.append(time(hour, 0))
    return slots

def get_booked_slots(db: Session, booking_date):
    bookings = db.query(Booking).filter(Booking.date == booking_date).all()
    return [b.start_time for b in bookings]

def create_booking(db: Session, data):
    end_time = (datetime.combine(data.date, data.start_time) + timedelta(hours=1)).time()
    booking = Booking(
        customer_name=data.customer_name,
        phone=data.phone,
        date=data.date,
        start_time=data.start_time,
        end_time=end_time
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking
