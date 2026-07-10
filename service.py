from sqlalchemy.orm import Session
<<<<<<< HEAD
from NguyenTrongKhang_IT215_SS13_BTTH1.BTTH1.model import MenuItem


def create_menu_service(db: Session, menu_data):
    try:
        menu = db.query(MenuItem).filter(
            MenuItem.dish_code == menu_data.dish_code
        ).first()

        if menu:
            raise ValueError("Mã món ăn đã tồn tại")

        new_menu = MenuItem(
            dish_code=menu_data.dish_code,
            dish_name=menu_data.dish_name,
            calorie_count=menu_data.calorie_count,
            price=menu_data.price,
            status=menu_data.status
        )

        db.add(new_menu)
        db.commit()
        db.refresh(new_menu)

        return new_menu
=======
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
>>>>>>> ff8b1bd9788ec6fbfac89ab6d6f428bc924e4f78

    except:
        db.rollback()
        raise


<<<<<<< HEAD
def get_all_menu_service(db: Session):
    return db.query(MenuItem).all()


def get_menu_by_id_service(db: Session, item_id: int):
    return db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()


def update_menu_service(db: Session, item_id: int, menu_data):
    try:
        menu = db.query(MenuItem).filter(
            MenuItem.id == item_id
        ).first()

        if not menu:
            return None

        update_data = menu_data.model_dump(exclude_unset=True)

        if "dish_code" in update_data:
            existed = db.query(MenuItem).filter(
                MenuItem.dish_code == update_data["dish_code"],
                MenuItem.id != item_id
            ).first()

            if existed:
                raise ValueError("Mã món ăn đã tồn tại")

        for key, value in update_data.items():
            setattr(menu, key, value)

        db.commit()
        db.refresh(menu)

        return menu
=======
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
>>>>>>> ff8b1bd9788ec6fbfac89ab6d6f428bc924e4f78

    except:
        db.rollback()
        raise


<<<<<<< HEAD
def delete_menu_service(db: Session, item_id: int):
    try:
        menu = db.query(MenuItem).filter(
            MenuItem.id == item_id
        ).first()

        if not menu:
            return False

        db.delete(menu)
=======
def delete_slot_service(db: Session, slot_id: int):
    try:
        slot = db.query(BoardingSlot).filter(
            BoardingSlot.id == slot_id
        ).first()

        if not slot:
            return False

        db.delete(slot)
>>>>>>> ff8b1bd9788ec6fbfac89ab6d6f428bc924e4f78
        db.commit()

        return True

    except:
        db.rollback()
        raise