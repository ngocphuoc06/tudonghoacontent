import os
from sqlalchemy.orm import Session
from src.models import Video
from src.script_generator import generate_script
from src.voice_generator import generate_voice
from src.video_fetcher import fetch_background_video
from src.video_editor import assemble_video

def process_video_task(video_id: int, db: Session):
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        return
        
    try:
        video.status = "processing"
        db.commit()
        
        # 1. Generate Script
        if video.script_text:
            script = video.script_text
        else:
            script = generate_script(video.topic, video.language)
            video.script_text = script
            db.commit()
        
        # 2. Generate Voice
        output_dir = "outputs"
        os.makedirs(output_dir, exist_ok=True)
        
        audio_path = os.path.join(output_dir, f"audio_{video.id}.mp3")
        generate_voice(script, audio_path, video.voice)
        
        # 3. Fetch Background Video
        video_query = video.video_query or "nature"
        bg_video_path = os.path.join(output_dir, f"bg_{video.id}.mp4")
        fetch_background_video(video_query, bg_video_path)
        
        # 4. Assemble Video
        if not os.path.exists(bg_video_path):
            raise Exception("Background video download failed.")
            
        bgm_path = "assets/music/bgm.mp3"
        final_video_path = os.path.join(output_dir, f"final_{video.id}.mp4")
        
        if os.path.exists(bgm_path):
            assemble_video(audio_path, bg_video_path, final_video_path, bgm_path=bgm_path)
        else:
            assemble_video(audio_path, bg_video_path, final_video_path)
        
        # Cleanup temp files
        try:
            os.remove(audio_path)
            os.remove(bg_video_path)
        except:
            pass
            
        video.status = "completed"
        video.file_path = final_video_path
        db.commit()
        
    except Exception as e:
        video.status = "failed"
        video.error_message = str(e)
        db.commit()
