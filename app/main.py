from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.tts import router as tts_router

app = FastAPI(
    title="GLOVE Backend API",
    description="API for the GLOVE AI system",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tts_router, prefix="/api/v1/tts", tags=["Text-to-Speech"])

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
