import httpx
import base64
from typing import List, Dict, AsyncGenerator
from app.config import settings

class CallMissedService:
    def __init__(self):
        self.base_url = settings.CALLMISSED_BASE_URL
        self.headers = {
            "Authorization": f"Bearer {settings.CALLMISSED_API_KEY}",
            "Content-Type": "application/json"
        }

    async def stream_chat(self, messages: List[Dict[str, str]]) -> AsyncGenerator[str, None]:
        """Streams text-to-text completions from kimi-k2.7-code using SSE."""
        payload = {
            "model": settings.CHAT_VISION_MODEL,
            "messages": messages,
            "stream": True
        }
        
        async with httpx.AsyncClient() as client:
            async with client.stream(
                "POST", 
                f"{self.base_url}/chat/completions", 
                json=payload, 
                headers=self.headers,
                timeout=60.0
            ) as response:
                response.raise_for_status()
                async for line in response.aiter_lines():
                    if line.strip():
                        yield f"{line}\n\n"

    async def generate_image(self, prompt: str) -> Dict:
        """Generates an image via flux-2-klein-9b model."""
        payload = {
            "model": settings.IMAGE_MODEL,
            "prompt": prompt,
            "response_format": "b64_json"  # or 'url' depending on preferred output
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/images/generations", 
                json=payload, 
                headers=self.headers,
                timeout=60.0
            )
            response.raise_for_status()
            return response.json()

    async def vision_analysis(self, question: str, image_bytes: bytes, mime_type: str) -> Dict:
        """Sends an image (converted to base64 data URI) + question to kimi-k2.7-code."""
        base64_image = base64.b64encode(image_bytes).decode("utf-8")
        image_data_url = f"data:{mime_type};base64,{base64_image}"

        payload = {
            "model": settings.CHAT_VISION_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": question},
                        {
                            "type": "image_url",
                            "image_url": {"url": image_data_url}
                        }
                    ]
                }
            ]
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/chat/completions", 
                json=payload, 
                headers=self.headers,
                timeout=60.0
            )
            response.raise_for_status()
            return response.json()