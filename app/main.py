from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from datetime import date
from .database import Base, engine, SessionLocal
from .schemas import BookingCreate
from . import crud, models
import os

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Entertainment Room Booking")

app.mount("/static", StaticFiles(directory="static"), name="static")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return FileResponse(os.path.join( "static", "booking.html"))

@app.get("/admin/calendar")
def root():
    return FileResponse(os.path.join( "static", "admin.html"))

@app.get("/slots")
def get_available_slots(date: date, db: Session = Depends(get_db)):
    all_slots = crud.generate_slots()
    booked = crud.get_booked_slots(db, date)
    available = [s for s in all_slots if s not in booked]
    return available

@app.post("/book")
def book_slot(data: BookingCreate, db: Session = Depends(get_db)):
    booked = crud.get_booked_slots(db, data.date)
    if data.start_time in booked:
        raise HTTPException(status_code=400, detail="Slot already booked")
    return crud.create_booking(db, data)

@app.get("/admin/bookings")
def admin_bookings(db: Session = Depends(get_db)):
    bookings = db.query(models.Booking).all()
    return [
        {
            "title": f"{b.customer_name} ({b.phone})",
            "start": f"{b.date}T{b.start_time}",
            "end": f"{b.date}T{b.end_time}"
        }
        for b in bookings
    ]
