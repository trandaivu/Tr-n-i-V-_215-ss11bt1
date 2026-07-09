from datetime import datetime

from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

import service
from database import Base, engine, get_db
from schemas import ParkingSlotCreate, ParkingSlotOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Parking Slot API")



def build_response(status_code: int, message: str, error: str | None,
                    data, path: str):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat(),
    }



@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=build_response(
            status_code=exc.status_code,
            message="Request failed",
            error=str(exc.detail),
            data=None,
            path=str(request.url.path),
        ),
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content=build_response(
            status_code=422,
            message="Validation error",
            error=str(exc.errors()),
            data=None,
            path=str(request.url.path),
        ),
    )


@app.exception_handler(SQLAlchemyError)
async def db_exception_handler(request: Request, exc: SQLAlchemyError):
    return JSONResponse(
        status_code=500,
        content=build_response(
            status_code=500,
            message="Database error",
            error=str(exc),
            data=None,
            path=str(request.url.path),
        ),
    )


@app.post("/parking-slots", status_code=201)
def create_parking_slot(payload: ParkingSlotCreate, request: Request, db: Session = Depends(get_db)):
    slot = service.create_parking_slot(db, payload)
    data = ParkingSlotOut.model_validate(slot).model_dump()
    return build_response(
        status_code=201,
        message="Parking slot created successfully",
        error=None,
        data=data,
        path=str(request.url.path),
    )


@app.get("/parking-slots")
def get_all_parking_slots(request: Request, db: Session = Depends(get_db)):
    slots = service.get_all_parking_slots(db)
    data = [ParkingSlotOut.model_validate(s).model_dump() for s in slots]
    return build_response(
        status_code=200,
        message="Parking slots retrieved successfully",
        error=None,
        data=data,
        path=str(request.url.path),
    )


@app.get("/parking-slots/{slot_id}")
def get_parking_slot(slot_id: int, request: Request, db: Session = Depends(get_db)):
    slot = service.get_parking_slot_by_id(db, slot_id)
    if slot is None:
        raise HTTPException(status_code=404, detail=f"Parking slot with id {slot_id} not found")
    data = ParkingSlotOut.model_validate(slot).model_dump()
    return build_response(
        status_code=200,
        message="Parking slot retrieved successfully",
        error=None,
        data=data,
        path=str(request.url.path),
    )