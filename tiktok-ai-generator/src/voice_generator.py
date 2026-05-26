import asyncio
import edge_tts
import os
from elevenlabs.client import ElevenLabs

async def _generate_audio(text: str, output_path: str, voice_type: str = "hoaimy"):
    voice = "vi-VN-HoaiMyNeural" if voice_type == "hoaimy" else "en-US-AriaNeural"
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_path)

def generate_voice(text: str, output_path: str = "temp_audio.mp3", voice_type: str = "hoaimy") -> str:
    """
    Converts text to speech using edge-tts or elevenlabs.
    Returns the path to the saved audio file.
    """
    if voice_type == "adam":
        api_key = os.getenv("ELEVENLABS_API_KEY")
        if not api_key or api_key == "your_elevenlabs_api_key_here":
            raise ValueError("Please set ELEVENLABS_API_KEY in .env file to use Adam voice")
        
        client = ElevenLabs(api_key=api_key)
        audio_stream = client.text_to_speech.convert(
            text=text,
            voice_id="pNInz6obpgDQGcFmaJgB", # ElevenLabs Adam Voice ID
            model_id="eleven_multilingual_v2",
        )
        
        with open(output_path, "wb") as f:
            for chunk in audio_stream:
                if chunk:
                    f.write(chunk)
    else:
        asyncio.run(_generate_audio(text, output_path, voice_type))
        
    return output_path
