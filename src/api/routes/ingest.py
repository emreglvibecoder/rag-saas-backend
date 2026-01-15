import shutil
import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from src.workers.tasks import process_pdf_task
from src.core.config import settings

router = APIRouter()

@router.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    """
    Kullanıcının yüklediği PDF'i alır, kaydeder ve asenkron işleme kuyruğuna atar.
    """
    # Sadece PDF kabul et
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Sadece PDF dosyaları yüklenebilir.")

    # Dosyayı diske kaydet
    file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Dosya kaydedilemedi: {str(e)}")

    # Celery görevini tetikle (.delay ile asenkron)
    task = process_pdf_task.delay(file_path, file.filename)

    return {
        "message": "Dosya alındı ve işleme sırasına eklendi.",
        "task_id": task.id,
        "filename": file.filename
    }