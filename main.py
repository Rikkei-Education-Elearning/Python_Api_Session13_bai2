from datetime import datetime
from typing import Optional, Literal

from fastapi import FastAPI, HTTPException, Depends, Request
from sqlalchemy.orm import Session
from sqlalchemy import text

from pydantic import BaseModel, Field, ConfigDict

from NguyenTrongKhang_IT215_SS13_BTTH2.BTTH2.database import get_db
from NguyenTrongKhang_IT215_SS13_BTTH2.BTTH2.service import (
    create_slot_service,
    get_all_slot_service,
    get_slot_by_id_service,
    update_slot_service,
    delete_slot_service
)

app = FastAPI()


class SlotCreate(BaseModel):
    slot_number: str
    room_size: Literal["SMALL", "MEDIUM", "LARGE"]
    price_per_day: float = Field(gt=0)
    status: Literal["VACANT", "OCCUPIED"] = "VACANT"


class SlotUpdate(BaseModel):
    slot_number: Optional[str] = None
    room_size: Optional[Literal["SMALL", "MEDIUM", "LARGE"]] = None
    price_per_day: Optional[float] = Field(default=None, gt=0)
    status: Optional[Literal["VACANT", "OCCUPIED"]] = None


class SlotResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slot_number: str
    room_size: str
    price_per_day: float
    status: str


def response(statusCode, message, error, data, path):
    return {
        "statusCode": statusCode,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }


@app.get("/health")
def health():
    return {"message": "API OK"}


@app.get("/database-health")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"message": "Database OK"}


@app.post("/boarding-slots")
def create_slot(
    request: Request,
    slot: SlotCreate,
    db: Session = Depends(get_db)
):
    try:
        result = create_slot_service(db, slot)

        return response(
            201,
            "Thêm khoang lưu trú thành công",
            None,
            SlotResponse.model_validate(result).model_dump(),
            request.url.path
        )

    except ValueError as e:
        raise HTTPException(400, str(e))


@app.get("/boarding-slots")
def get_all_slots(
    request: Request,
    db: Session = Depends(get_db)
):
    slots = get_all_slot_service(db)

    return response(
        200,
        "Lấy danh sách thành công",
        None,
        [SlotResponse.model_validate(i).model_dump() for i in slots],
        request.url.path
    )


@app.get("/boarding-slots/{slot_id}")
def get_slot(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    slot = get_slot_by_id_service(db, slot_id)

    if not slot:
        raise HTTPException(404, "Boarding slot not found")

    return response(
        200,
        "Lấy thông tin thành công",
        None,
        SlotResponse.model_validate(slot).model_dump(),
        request.url.path
    )


@app.put("/boarding-slots/{slot_id}")
def update_slot(
    slot_id: int,
    slot: SlotUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    try:
        result = update_slot_service(db, slot_id, slot)

        if not result:
            raise HTTPException(404, "Boarding slot not found")

        return response(
            200,
            "Cập nhật khoang lưu trú thành công",
            None,
            SlotResponse.model_validate(result).model_dump(),
            request.url.path
        )

    except ValueError as e:
        raise HTTPException(400, str(e))


@app.delete("/boarding-slots/{slot_id}")
def delete_slot(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    result = delete_slot_service(db, slot_id)

    if not result:
        raise HTTPException(404, "Boarding slot not found")

    return response(
        200,
        "Xóa khoang lưu trú thành công",
        None,
        None,
        request.url.path
    )