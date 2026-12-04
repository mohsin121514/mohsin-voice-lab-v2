from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.voice_engine import voice_engine

app = FastAPI(
    title="MOHSIN VOICE LAB V2",
    description="Professional AI Voice Generation Platform",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class VoiceRequest(BaseModel):
    text: str = Field(min_length=1, max_length=10000)
    language: str = "English"
    voice: str = "Ryan"


@app.get("/")
def home():
    return {
        "project": "MOHSIN VOICE LAB V2",
        "status": "online",
        "version": "2.0.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/voices")
def voices():
    return {
        "languages": ["English", "Russian"],
        "available_voices": ["Ryan", "Aiden"],
        "engine": voice_engine.get_status()
    }


@app.post("/generate")
def generate_voice(request: VoiceRequest):

    if request.language not in ["English", "Russian"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported language"
        )

    if request.voice not in ["Ryan", "Aiden"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported voice"
        )

    try:
        audio_path = voice_engine.generate(
            text=request.text,
            language=request.language,
            voice=request.voice
        )

        return FileResponse(
            audio_path,
            media_type="audio/wav",
            filename="mohsin_voice.wav"
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Voice generation is temporarily unavailable."
        )
