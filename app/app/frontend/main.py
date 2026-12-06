import os
import tempfile
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from app.voice_engine import generate_audio, VOICES

app = FastAPI(title="Mohsin Voice Lab")

class GenerateRequest(BaseModel):
    text: str
    language: str = "en"
    voice: str = "af_heart"
    speed: float = 1.0

@app.get("/")
def home():
    return {"message": "Mohsin Voice Lab is running"}

@app.get("/health")
def health():
    return {"status": "online"}

@app.get("/voices")
def voices():
    return VOICES

@app.post("/generate")
def generate(request: GenerateRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text is required")

    try:
        output = tempfile.NamedTemporaryFile(
            suffix=".wav", delete=False
        )
        output_path = output.name
        output.close()

        generate_audio(
            text=request.text,
            language=request.language,
            voice=request.voice,
            speed=request.speed,
            output_path=output_path
        )

        return FileResponse(
            output_path,
            media_type="audio/wav",
            filename="mohsin_voice.wav",
            background=None
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
