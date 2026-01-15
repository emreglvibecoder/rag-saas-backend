import os
from src.workers.tasks import process_pdf_task

# Dosya yolunu belirle (uploads klasörüne koyduğun dosya)
file_name = "2310.19736.pdf"
file_path = os.path.join("uploads", file_name)

if os.path.exists(file_path):
    print(f"🚀 '{file_name}' işlenmek üzere kuyruğa gönderiliyor...")
    
    # .delay() metodu görevi Celery kuyruğuna (Redis) atar
    task = process_pdf_task.delay(file_path, file_name)
    
    print(f"✅ Görev ID: {task.id}")
    print("Worker terminalini kontrol et, işlem orada başlayacak!")
else:
    print(f"❌ Hata: '{file_path}' dosyası bulunamadı. Lütfen uploads klasörüne bir PDF koy.")