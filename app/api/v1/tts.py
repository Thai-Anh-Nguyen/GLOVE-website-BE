from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from app.schemas.tts import TTSRequest
from app.services.tts_service import TTSService
import os
from starlette.background import BackgroundTask

router = APIRouter()

def cleanup_file(path: str):
    try:
        if os.path.exists(path):
            os.remove(path)
    except Exception as e:
        print(f"Error cleaning up file {path}: {e}")

@router.post("/generate")
async def generate_speech(request: TTSRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
        
    try:
        audio_file_path = await TTSService.generate_audio(request.text)
        
        # Return the file and delete it after sending
        return FileResponse(
            path=audio_file_path,
            media_type="audio/mpeg",
            filename="speech.mp3",
            background=BackgroundTask(cleanup_file, audio_file_path)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
