from fastapi import FastAPI, UploadFile, File, Form, HTTPException,Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import httpx
from pydantic import BaseModel
from typing import List, Dict
from app.services import CallMissedService
from fastapi.templating import Jinja2Templates



app = FastAPI(
    title="CallMissed Custom AI Backend API",
    description="Product-ready API serving streaming chat, flux image gen, and vision analysis.",
    version="1.0.0"
)

# Enable CORS so any frontend can interact with backend easily
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ai_service = CallMissedService()


templates = Jinja2Templates(directory="app/templates")
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Serves the primary production dashboard engine."""
    
    return templates.TemplateResponse(request=request, name="index.html")

class ChatPayload(BaseModel):
    messages: List[Dict[str, str]]

class ImagePayload(BaseModel):
    prompt: str


@app.post("/api/v1/chat")
async def chat_endpoint(payload: ChatPayload):
    """POST endpoint for streaming conversation history using 'kimi-k2.7-code'."""
    try:
        return StreamingResponse(
            ai_service.stream_chat(payload.messages), 
            media_type="text/event-stream"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/images/generations")
async def generate_image_endpoint(payload: ImagePayload):
    """POST endpoint for image generation using 'flux-2-klein-9b'."""
    try:
        data = await ai_service.generate_image(prompt=payload.prompt)
        return data
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=e.response.text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/vision")
async def vision_endpoint(question: str = Form(...), file: UploadFile = File(...)):
    """Multipart form endpoint accepting an image file + text question for 'kimi-k2.7-code'."""
    try:
        file_bytes = await file.read()
        data = await ai_service.vision_analysis(
            question=question, 
            image_bytes=file_bytes, 
            mime_type=file.content_type
        )
        return data
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=e.response.text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))