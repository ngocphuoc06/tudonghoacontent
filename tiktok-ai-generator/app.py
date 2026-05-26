from fastapi import FastAPI, BackgroundTasks, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
load_dotenv()

from sqlalchemy.orm import Session
from src.database import SessionLocal, engine, Base
from src.models import Video
from src.schemas import VideoCreate, VideoResponse
from src.video_pipeline import process_video_task

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI TikTok/Reels Generator API",
    description="API for automating short video creation",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
import os

# Create outputs dir
os.makedirs("outputs", exist_ok=True)
app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

from pydantic import BaseModel
class IdeaRequest(BaseModel):
    topic: str
    language: str = "vi"

@app.post("/api/ideas")
def get_ideas(req: IdeaRequest):
    from src.script_generator import generate_ideas
    try:
        ideas = generate_ideas(req.topic, req.language)
        return {"ideas": ideas}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/videos", response_model=VideoResponse)
def create_video(video_req: VideoCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    # 1. Create record in Database
    new_video = Video(
        topic=video_req.topic,
        language=video_req.language,
        voice=video_req.voice,
        video_query=video_req.video_query,
        script_text=video_req.custom_script,
        status="pending"
    )
    db.add(new_video)
    db.commit()
    db.refresh(new_video)
    
    # 2. Add task to background processing
    background_tasks.add_task(process_video_task, new_video.id, db)
    
    return new_video

@app.get("/api/videos", response_model=list[VideoResponse])
def get_videos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    videos = db.query(Video).order_by(Video.created_at.desc()).offset(skip).limit(limit).all()
    return videos

@app.get("/api/videos/{video_id}", response_model=VideoResponse)
def get_video(video_id: int, db: Session = Depends(get_db)):
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
    return video

@app.delete("/api/videos/{video_id}")
def delete_video(video_id: int, db: Session = Depends(get_db)):
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")
        
    if video.file_path and os.path.exists(video.file_path):
        try:
            os.remove(video.file_path)
        except Exception as e:
            print(f"Failed to delete file {video.file_path}: {e}")
            
    db.delete(video)
    db.commit()
    return {"message": "Video deleted successfully"}
