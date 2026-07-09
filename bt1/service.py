from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from models import ParkingSlot
from schemas import ParkingSlotCreate


def create_parking_slot(db: Session, slot_data: ParkingSlotCreate) -> ParkingSlot:
    """Tạo mới một ô đỗ xe, có xử lý transaction an toàn."""
    new_slot = ParkingSlot(
        slot_code=slot_data.slot_code,
        zone_name=slot_data.zone_name,
        max_weight=slot_data.max_weight,
        is_available=slot_data.is_available,
    )
    try:
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return new_slot
    except SQLAlchemyError as e:
        db.rollback()
        raise e


def get_all_parking_slots(db: Session):
    """Lấy danh sách toàn bộ ô đỗ xe."""
    return db.query(ParkingSlot).all()


def get_parking_slot_by_id(db: Session, slot_id: int):
    """Lấy chi tiết một ô đỗ xe theo id. Trả về None nếu không tìm thấy."""
    return db.query(ParkingSlot).filter(ParkingSlot.id == slot_id).first()