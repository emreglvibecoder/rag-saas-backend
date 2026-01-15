from src.workers.celery_app import celery_app
from src.services.ingestion_service import process_pdf

@celery_app.task(name="process_pdf_task")
def process_pdf_task(file_path: str, filename: str):
    """
    Arkaplanda çalışan PDF işleme görevi
    """
    try:
        result = process_pdf(file_path, filename)
        return result
    except Exception as e:
        return {"status": "error", "message": str(e)}