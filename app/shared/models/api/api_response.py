from pydantic import BaseModel
from typing import Generic, TypeVar, Optional

T = TypeVar("T")

class HttpResponse(BaseModel, Generic[T]):
    status_code: int
    data: Optional[T]
    message: str
    success: bool
