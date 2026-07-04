import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    CALLMISSED_API_KEY: str = os.getenv("CALLMISSED_API_KEY", "")
    CALLMISSED_BASE_URL: str = "https://api.callmissed.com/v1"

    CHAT_VISION_MODEL: str = "kimi-k2.7-code"
    IMAGE_MODEL: str = "flux-2-klein-9b"

settings = Settings()