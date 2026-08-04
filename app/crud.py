from sqlalchemy.orm import Session
from app.models import UploadedDataset


def create_dataset(
    db: Session,
    filename: str,
    rows: int,
    columns: int,
    dataset_type: str
):
    dataset = UploadedDataset(
        filename=filename,
        rows=rows,
        columns=columns,
        dataset_type=dataset_type
    )

    db.add(dataset)
    db.commit()
    db.refresh(dataset)

    return dataset


def get_all_datasets(db: Session):
    return db.query(UploadedDataset).all()