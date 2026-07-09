from NguyenTrongKhang_IT215_SS13_BTTH2.BTTH2.database import Base, engine
from sqlalchemy import Column, Integer, String, Float


class BoardingSlot(Base):
    __tablename__ = "boarding_slots"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    slot_number = Column(String(50), unique=True, nullable=False, index=True)
    room_size = Column(String(30), nullable=False)
    price_per_day = Column(Float, nullable=False)
    status = Column(String(30), default="VACANT", nullable=False)


Base.metadata.create_all(bind=engine)