from datetime import datetime

from fastapi import FastAPI, HTTPException, Depends, Request
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Literal

from sqlalchemy.orm import Session
from sqlalchemy import text

from NguyenTrongKhang_IT215_SS13_BTTH1.BTTH1.database import get_db
from NguyenTrongKhang_IT215_SS13_BTTH1.BTTH1.model import MenuItem

from NguyenTrongKhang_IT215_SS13_BTTH1.BTTH1.service import (
    create_menu_service,
    get_all_menu_service,
    get_menu_by_id_service,
    update_menu_service,
    delete_menu_service
)

app = FastAPI()


class MenuCreate(BaseModel):
    dish_code: str
    dish_name: str = Field(min_length=1)
    calorie_count: int = Field(gt=0)
    price: float = Field(gt=0)
    status: Literal["AVAILABLE", "OUT_OF_STOCK"] = "AVAILABLE"


class MenuUpdate(BaseModel):
    dish_code: Optional[str] = None
    dish_name: Optional[str] = None
    calorie_count: Optional[int] = Field(default=None, gt=0)
    price: Optional[float] = Field(default=None, gt=0)
    status: Optional[Literal["AVAILABLE", "OUT_OF_STOCK"]] = None


class MenuResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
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
def db_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"message": "Database OK"}


@app.post("/menu-items")
def create_menu(
    request: Request,
    menu: MenuCreate,
    db: Session = Depends(get_db)
):
    try:
        new_menu = create_menu_service(db, menu)

        return response(
            201,
            "Thêm món ăn thành công",
            None,
            MenuResponse.model_validate(new_menu).model_dump(),
            request.url.path
        )

    except ValueError as e:
        raise HTTPException(400, str(e))


@app.get("/menu-items")
def get_all(
    request: Request,
    db: Session = Depends(get_db)
):
    menus = get_all_menu_service(db)

    return response(
        200,
        "Lấy danh sách thành công",
        None,
        [MenuResponse.model_validate(i).model_dump() for i in menus],
        request.url.path
    )


@app.get("/menu-items/{item_id}")
def get_one(
    item_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    menu = get_menu_by_id_service(db, item_id)

    if not menu:
        raise HTTPException(404, "Menu item not found")

    return response(
        200,
        "Lấy thông tin thành công",
        None,
        MenuResponse.model_validate(menu).model_dump(),
        request.url.path
    )


@app.put("/menu-items/{item_id}")
def update_menu(
    item_id: int,
    menu: MenuUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    try:
        result = update_menu_service(db, item_id, menu)

        if not result:
            raise HTTPException(404, "Menu item not found")

        return response(
            200,
            "Cập nhật món ăn thành công",
            None,
            MenuResponse.model_validate(result).model_dump(),
            request.url.path
        )

    except ValueError as e:
        raise HTTPException(400, str(e))


@app.delete("/menu-items/{item_id}")
def delete_menu(
    item_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    ok = delete_menu_service(db, item_id)

    if not ok:
        raise HTTPException(404, "Menu item not found")

    return response(
        200,
        "Xóa món ăn thành công",
        None,
        None,
        request.url.path
    )