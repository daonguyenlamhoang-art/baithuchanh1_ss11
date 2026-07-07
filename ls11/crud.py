from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from datetime import datetime
from models import ParkingSlot


def create_parking_slot(db, slot):
    try:
        parking = ParkingSlot(slot_code=slot.slot_code,zone_name=slot.zone_name,max_weight=slot.max_weight)
        db.add(parking)
        db.commit()
        db.refresh(parking)
        return {
            "statusCode": 201,
            "message": "Thêm vị trí đỗ xe thành công",
            "error": None,
            "data": {
                "id": parking.id,
                "slot_code": parking.slot_code,
                "zone_name": parking.zone_name,
                "max_weight": parking.max_weight,
                "is_available": parking.is_available
            },
            "path": "/parking-slots",
            "timestamp": str(datetime.now())
        }

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Slot code đã tồn tại"
        )


def get_all_parking_slots(db):

    parking_list = db.query(ParkingSlot).all()

    return {
        "statusCode": 200,
        "message": "Lấy danh sách vị trí đỗ xe thành công",
        "error": None,
        "data": parking_list,
        "path": "/parking-slots",
        "timestamp": str(datetime.now())
    }


def get_parking_slot_by_id(db, slot_id):
    parking = db.query(ParkingSlot).filter(
        ParkingSlot.id == slot_id).first()
    if parking is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parking slot not found"
        )
    return {
        "statusCode": 200,
        "message": "Lấy thông tin vị trí đỗ xe thành công",
        "error": None,
        "data": parking,
        "path": f"/parking-slots/{slot_id}",
        "timestamp": str(datetime.now())
    }