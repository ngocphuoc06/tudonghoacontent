from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class VideoCreate(BaseModel):
    topic: str
    language: str = "vi" # vi or en
    voice: str = "hoaimy" # hoaimy, aria, or adam
    video_query: Optional[str] = None # Optional custom background query
    custom_script: Optional[str] = None # Optional user-provided script

class VideoResponse(BaseModel):
    id: int
    topic: str
    status: str
    script_text: Optional[str] = None
    file_path: Optional[str] = None
    error_message: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
