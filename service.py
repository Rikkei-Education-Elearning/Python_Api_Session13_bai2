from sqlalchemy.orm import Session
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

    except:
        db.rollback()
        raise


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

    except:
        db.rollback()
        raise


def delete_menu_service(db: Session, item_id: int):
    try:
        menu = db.query(MenuItem).filter(
            MenuItem.id == item_id
        ).first()

        if not menu:
            return False

        db.delete(menu)
        db.commit()

        return True

    except:
        db.rollback()
        raise