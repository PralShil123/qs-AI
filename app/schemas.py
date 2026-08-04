from datetime import datetime
from pydantic import BaseModel


class DatasetResponse(BaseModel):

    id: int

    file_name: str

    rows: int

    columns: int

    quality_score: float

    uploaded_at: datetime

    class Config:

        from_attributes = True