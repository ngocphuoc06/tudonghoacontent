import os
from google import genai

def generate_script(topic: str, language: str = "vi") -> str:
    """
    Generates a short script (approx 30-60s) for TikTok/Reels using Gemini.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_api_key_here":
        raise ValueError("Please set GEMINI_API_KEY in .env file")
        
    client = genai.Client(api_key=api_key)
    
    if language == "vi":
        prompt = f"""
        Viết một kịch bản ngắn (khoảng 30-60 giây đọc) cho một video TikTok/Reels về chủ đề: "{topic}".
        Yêu cầu:
        - Mở đầu thu hút sự chú ý.
        - Nội dung súc tích, dễ hiểu.
        - Kết thúc bằng một câu kêu gọi hành động (Call to action).
        - Trả về CHỈ nội dung kịch bản, không có tiêu đề, không có ghi chú, không có ngoặc đơn mô tả hành động.
        """
    else:
        prompt = f"""
        Write a short script (approx 30-60 seconds speaking time) for a TikTok/Reels video about: "{topic}".
        Requirements:
        - Hook the viewer at the beginning.
        - Concise and easy to understand content.
        - End with a call to action.
        - Return ONLY the script text, no titles, no notes, no action brackets.
        """
        
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents=prompt,
    )
    return response.text.strip()

def generate_ideas(topic: str, language: str = "vi") -> list:
    """
    Generates 3-5 video ideas based on a general topic using Gemini.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "your_gemini_api_key_here":
        raise ValueError("Please set GEMINI_API_KEY in .env file")
        
    client = genai.Client(api_key=api_key)
    
    if language == "vi":
        prompt = f"Gợi ý 4 ý tưởng làm video ngắn TikTok/Reels hấp dẫn xoay quanh chủ đề: '{topic}'. Mỗi ý tưởng chỉ viết 1 câu ngắn gọn. Không viết số thứ tự, chỉ trả về các câu cách nhau bởi dấu xuống dòng."
    else:
        prompt = f"Suggest 4 catchy short video TikTok/Reels ideas about: '{topic}'. Each idea should be a single short sentence. Do not include numbers, return only the sentences separated by newlines."
        
    response = client.models.generate_content(
        model='gemini-1.5-flash',
        contents=prompt,
    )
    ideas = [line.strip() for line in response.text.strip().split("\n") if line.strip()]
    
    # Filter out empty or numbered prefixes just in case Gemini ignored instructions
    clean_ideas = []
    for idea in ideas:
        # Strip leading numbers like "1. ", "- ", etc
        clean_idea = idea.lstrip("0123456789.-* ")
        if clean_idea:
            clean_ideas.append(clean_idea)
            
    return clean_ideas[:4]
