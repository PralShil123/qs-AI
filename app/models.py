from sqlalchemy import Column, Integer, String
from app.database import Base


class UploadedDataset(Base):
    __tablename__ = "uploaded_datasets"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String, nullable=False)

    rows = Column(Integer, nullable=False)

    columns = Column(Integer, nullable=False)

    dataset_type = Column(String, nullable=False)