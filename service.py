from sqlalchemy.orm import Session
from NguyenTrongKhang_IT215_SS13_BTTH2.BTTH2.model import BoardingSlot


def create_slot_service(db: Session, slot_data):
    try:
        slot = db.query(BoardingSlot).filter(
            BoardingSlot.slot_number == slot_data.slot_number
        ).first()

        if slot:
            raise ValueError("Slot number already exists")

        new_slot = BoardingSlot(
            slot_number=slot_data.slot_number,
            room_size=slot_data.room_size,
            price_per_day=slot_data.price_per_day,
            status=slot_data.status
        )

        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)

        return new_slot

    except:
        db.rollback()
        raise


def get_all_slot_service(db: Session):
    return db.query(BoardingSlot).all()


def get_slot_by_id_service(db: Session, slot_id: int):
    return db.query(BoardingSlot).filter(
        BoardingSlot.id == slot_id
    ).first()


def update_slot_service(db: Session, slot_id: int, slot_data):
    try:
        slot = db.query(BoardingSlot).filter(
            BoardingSlot.id == slot_id
        ).first()

        if not slot:
            return None

        update_data = slot_data.model_dump(exclude_unset=True)

        if "slot_number" in update_data:
            existed = db.query(BoardingSlot).filter(
                BoardingSlot.slot_number == update_data["slot_number"],
                BoardingSlot.id != slot_id
            ).first()

            if existed:
                raise ValueError("Slot number already exists")

        for key, value in update_data.items():
            setattr(slot, key, value)

        db.commit()
        db.refresh(slot)

        return slot

    except:
        db.rollback()
        raise


def delete_slot_service(db: Session, slot_id: int):
    try:
        slot = db.query(BoardingSlot).filter(
            BoardingSlot.id == slot_id
        ).first()

        if not slot:
            return False

        db.delete(slot)
        db.commit()

        return True

    except:
        db.rollback()
        raise