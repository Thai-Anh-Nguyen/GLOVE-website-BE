import os
import tempfile
import asyncio
from gtts import gTTS

class TTSService:
    @staticmethod
    async def generate_audio(text: str) -> str:
        """
        Generates audio from text using gTTS and returns the path to the temporary file.
        Uses asyncio.to_thread to prevent blocking the event loop.
        """
        def _generate():
            tts = gTTS(text=text, lang='en')
            # Create a temporary file
            fd, temp_path = tempfile.mkstemp(suffix='.mp3')
            os.close(fd)
            tts.save(temp_path)
            return temp_path
            
        return await asyncio.to_thread(_generate)
