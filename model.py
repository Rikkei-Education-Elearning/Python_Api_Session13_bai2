<<<<<<< HEAD
from NguyenTrongKhang_IT215_SS13_BTTH1.BTTH1.database import Base, engine
from sqlalchemy import Column, Integer, String, Float


class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    dish_code = Column(String(50), unique=True, nullable=False, index=True)
    dish_name = Column(String(100), nullable=False)
    calorie_count = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    status = Column(String(30), default="AVAILABLE", nullable=False)
=======
from NguyenTrongKhang_IT215_SS13_BTTH2.BTTH2.database import Base, engine
from sqlalchemy import Column, Integer, String, Float


class BoardingSlot(Base):
    __tablename__ = "boarding_slots"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    slot_number = Column(String(50), unique=True, nullable=False, index=True)
    room_size = Column(String(30), nullable=False)
    price_per_day = Column(Float, nullable=False)
    status = Column(String(30), default="VACANT", nullable=False)
>>>>>>> ff8b1bd9788ec6fbfac89ab6d6f428bc924e4f78


Base.metadata.create_all(bind=engine)