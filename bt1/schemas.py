from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field



class ParkingSlotCreate(BaseModel):
    slot_code: str = Field(..., min_length=1, description="Mã ô đỗ xe, duy nhất")
    zone_name: str = Field(..., min_length=3, description="Tên khu vực, tối thiểu 3 ký tự")
    max_weight: int = Field(..., gt=0, description="Tải trọng tối đa, phải lớn hơn 0")
    is_available: bool = True


class ParkingSlotOut(BaseModel):
    id: int
    slot_code: str
    zone_name: str
    max_weight: int
    is_available: bool

    class Config:
        from_attributes = True 



class ApiResponse(BaseModel):
    statusCode: int
    message: str
    error: Optional[str] = None
    data: Optional[Any] = None
    path: str
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())