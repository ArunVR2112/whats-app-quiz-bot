# app/routes/upload_routes.py

import os
import shutil

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.services.parser.import_service import (
    ImportService,
)

router = APIRouter(
    prefix="/upload",
    tags=["upload"],
)

UPLOAD_DIR = "app/pdfs"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True,
)


@router.post("/pdf")
async def upload_pdf(

    file: UploadFile = File(...),

    db: Session = Depends(get_db),
):

    if not file.filename.endswith(".pdf"):

        return {

            "success": False,

            "message": "Only PDF allowed",
        }

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename,
    )

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer,
        )

    service = ImportService(db)

    result = service.import_pdf(
        file_path
    )

    return result