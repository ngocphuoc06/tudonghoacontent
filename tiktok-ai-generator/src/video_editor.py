import os
from moviepy import VideoFileClip, AudioFileClip, CompositeAudioClip
import moviepy.video.fx as vfx
import moviepy.audio.fx as afx

def assemble_video(audio_path: str, video_path: str, output_path: str = "final_video.mp4", bgm_path: str = None):
    """
    Combines audio and video, crops video to 9:16 ratio, mixes optional BGM.
    """
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found: {audio_path}")
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video file not found: {video_path}")
        
    voice_audio = AudioFileClip(audio_path)
    video = VideoFileClip(video_path)
    
    # Loop video if shorter than audio
    if video.duration < voice_audio.duration:
        video = video.with_effects([vfx.Loop(duration=voice_audio.duration)])
    else:
        video = video.subclipped(0, voice_audio.duration)
        
    # Crop to 9:16
    w, h = video.size
    target_ratio = 9 / 16
    current_ratio = w / h
    if current_ratio > target_ratio:
        # Crop width
        new_w = h * target_ratio
        x_center = w / 2
        video = video.cropped(x1=x_center - new_w/2, y1=0, x2=x_center + new_w/2, y2=h)
    
    # Mix BGM if provided
    if bgm_path and os.path.exists(bgm_path):
        bgm = AudioFileClip(bgm_path)
        # Loop BGM if shorter than voice
        if bgm.duration < voice_audio.duration:
            bgm = bgm.with_effects([afx.AudioLoop(duration=voice_audio.duration)])
        else:
            bgm = bgm.subclipped(0, voice_audio.duration)
        
        # Lower BGM volume
        bgm = bgm.with_volume_scaled(0.15)
        
        # Combine audios
        final_audio = CompositeAudioClip([voice_audio, bgm])
    else:
        final_audio = voice_audio

    final_clip = video.with_audio(final_audio)
    
    # Write the result
    final_clip.write_videofile(
        output_path, 
        codec="libx264", 
        audio_codec="aac",
        fps=30,
        preset="ultrafast",
        logger=None # Suppress verbose output
    )
    
    # Close clips to free memory
    voice_audio.close()
    if bgm_path and os.path.exists(bgm_path):
        bgm.close()
    video.close()
    final_clip.close()
    
    return output_path
