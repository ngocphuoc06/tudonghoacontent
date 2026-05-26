import os
import sys
from dotenv import load_dotenv
from src.script_generator import generate_script
from src.voice_generator import generate_voice
from src.video_fetcher import fetch_background_video
from src.video_editor import assemble_video

# Load environment variables
load_dotenv()

# Force UTF-8 output for Windows terminal
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

def main():
    print("=== AI TIKTOK/REELS GENERATOR ===")
    print("Chọn giọng đọc / Select voice:")
    print("1. Tiếng Việt (Hoài My - Miễn phí)")
    print("2. English (Aria - Miễn phí)")
    print("3. English (Adam Viral TikTok)")
    voice_choice = input("Lựa chọn / Choice (1, 2, or 3): ")
    
    if voice_choice.strip() == "3":
        language = "en"
        voice_type = "adam"
    elif voice_choice.strip() == "2":
        language = "en"
        voice_type = "aria"
    else:
        language = "vi"
        voice_type = "hoaimy"
    
    topic_prompt = "Nhập chủ đề video bạn muốn tạo (VD: 3 sự thật thú vị về vũ trụ): " if language == "vi" else "Enter the video topic (e.g., 3 interesting facts about space): "
    topic = input(topic_prompt)
    
    if not topic:
        print("Chủ đề không được để trống! / Topic cannot be empty!")
        return

    try:
        # Step 1: Generate Script
        print("\n[1/4] Đang viết kịch bản..." if language == "vi" else "\n[1/4] Generating script...")
        script = generate_script(topic, language)
        print(f"Kịch bản:\n{'-'*20}\n{script}\n{'-'*20}")
        
        # Step 2: Generate Voice
        print("\n[2/4] Đang tạo giọng đọc (TTS)..." if language == "vi" else "\n[2/4] Generating voice (TTS)...")
        audio_path = "temp_audio.mp3"
        generate_voice(script, audio_path, voice_type)
        print(f"Đã lưu âm thanh tại: {audio_path}")
        
        # Step 3: Fetch Background Video
        print("\n[3/4] Đang tìm video nền tĩnh..." if language == "vi" else "\n[3/4] Fetching background video...")
        video_query = input("Nhập từ khóa tìm kiếm video nền (VD: space, nature, abstract): " if language == "vi" else "Enter an ENGLISH keyword for background video (e.g., space, nature, abstract): ")
        if not video_query:
            video_query = "nature"
            
        video_path = "temp_video.mp4"
        print(f"Đang tìm video cho từ khóa '{video_query}'..." if language == "vi" else f"Searching video for keyword '{video_query}'...")
        fetch_background_video(video_query, video_path)
        
        if not os.path.exists(video_path):
            print("Không tải được video nền (có thể thiếu Pexels API Key). Đang dừng ở bước tạo Audio." if language == "vi" else "Failed to download background video. Stopping at audio generation.")
            return
            
        print(f"Đã lưu video nền tại: {video_path}")
        
        # Step 4: Assemble Video
        print("\n[4/4] Đang ghép Audio và Video lại với nhau...")
        output_file = "final_output.mp4"
        assemble_video(audio_path, video_path, output_file)
        print(f"\n✅ HOÀN THÀNH! Video của bạn đã sẵn sàng tại: {os.path.abspath(output_file)}")
            
    except Exception as e:
        print(f"\n❌ Đã xảy ra lỗi: {str(e)}")

if __name__ == "__main__":
    main()
