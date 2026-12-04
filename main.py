from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="MOHSIN VOICE LAB",
    description="AI Voice Generation Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "project": "MOHSIN VOICE LAB",
        "status": "online",
        "message": "AI Voice Lab API is running!"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
