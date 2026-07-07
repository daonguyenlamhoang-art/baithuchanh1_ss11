from fastapi import FastAPI
from database import SessionLocal, engine
from models import Base
from schemas import ParkingSlotCreate
import crud

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.post("/parking-slots")
def create_parking_slot(slot: ParkingSlotCreate):
    db = SessionLocal()
    result = crud.create_parking_slot(db, slot)
    db.close()
    return result


@app.get("/parking-slots")
def get_all_parking_slots():
    db = SessionLocal()
    result = crud.get_all_parking_slots(db)
    db.close()
    return result


@app.get("/parking-slots/{slot_id}")
def get_parking_slot(slot_id: int):
    db = SessionLocal()
    result = crud.get_parking_slot_by_id(db, slot_id)
    db.close()
    return result