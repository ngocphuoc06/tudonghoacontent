import os
import requests
import random

def fetch_background_video(query: str, output_path: str = "temp_video.mp4") -> str:
    """
    Fetches a vertical video from Pexels based on the query.
    Returns the path to the saved video file.
    """
    api_key = os.getenv("PEXELS_API_KEY")
    if not api_key or api_key == "your_pexels_api_key_here":
        print("Warning: Pexels API key not found. You need it to download background videos.")
        return ""
        
    headers = {
        "Authorization": api_key
    }
    
    # Search for vertical orientation videos
    url = f"https://api.pexels.com/videos/search?query={query}&orientation=portrait&per_page=15"
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        raise Exception(f"Failed to fetch video: {response.text}")
        
    data = response.json()
    if not data.get("videos"):
        raise Exception(f"No videos found for query: {query}")
        
    # Pick a random video from the top results
    video = random.choice(data["videos"])
    
    # Get the highest quality HD link
    video_files = video.get("video_files", [])
    if not video_files:
        raise Exception("No video files found for the selected video.")
        
    # Sort by quality/resolution (this is a simple heuristic, 'hd' quality with large size)
    hd_files = [f for f in video_files if f.get("quality") == "hd"]
    target_file = hd_files[0] if hd_files else video_files[0]
    
    download_link = target_file.get("link")
    
    # Download the video
    print(f"Downloading background video from Pexels...")
    vid_res = requests.get(download_link, stream=True)
    with open(output_path, 'wb') as f:
        for chunk in vid_res.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                
    return output_path
