
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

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
    voice: str = "Default"
    speed: float = Field(default=1.0, ge=0.5, le=2.0)


@app.get("/")
def home():
    return {
        "project": "MOHSIN VOICE LAB V2",
        "status": "online",
        "message": "Professional AI Voice Platform"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/voices")
def voices():
    return {
        "languages": ["English", "Russian"],
        "engine_status": "not_connected",
        "message": "AI voice engine integration is pending."
    }


@app.post("/generate")
def generate_voice(request: VoiceRequest):
    raise HTTPException(
        status_code=503,
        detail="AI voice engine is not connected yet."
    )
