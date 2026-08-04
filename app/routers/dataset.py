from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Depends
)

from sqlalchemy.orm import Session

import os

from app.database import SessionLocal
from app import crud
from app.services.upload_service import UploadService


# ----------------------------------------
# Router
# ----------------------------------------

router = APIRouter(
    prefix="/dataset",
    tags=["Dataset"]
)

UPLOAD_FOLDER = "datasets"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ----------------------------------------
# Database Dependency
# ----------------------------------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ----------------------------------------
# Upload Dataset
# ----------------------------------------

@router.post("/upload")
async def upload_dataset(
    business_goal: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    file_location = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_location, "wb") as f:
        f.write(await file.read())

    result = UploadService.analyze_dataset(
        file_location,
        business_goal
    )

    df = result["dataframe"]

    dataset = crud.create_dataset(
        db=db,
        filename=file.filename,
        rows=df.shape[0],
        columns=df.shape[1],
        dataset_type=result["dataset_type"]
    )

    return {

        "message": "Enterprise analysis completed successfully",

        "dataset_id": dataset.id,

        "filename": file.filename,

        "business_goal": result["business_goal"],

        "dataset_type": result["dataset_type"],

        "rows": df.shape[0],

        "columns": df.shape[1],

        "quality_report": result["quality_report"],

        "hr_analysis": result["hr_analysis"],

        "customer_analysis": result["customer_analysis"],

        "strategy_report": result["strategy_report"],

        "enterprise_report": result["enterprise_report"]

    }


# ----------------------------------------
# Get Uploaded Datasets
# ----------------------------------------

@router.get("/all")
def get_all_datasets(
    db: Session = Depends(get_db)
):

    return crud.get_all_datasets(db)