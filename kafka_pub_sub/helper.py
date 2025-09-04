import whisper
import os
from dotenv import load_dotenv

load_dotenv()


def start_transcription(file_path):
    print(f"transcribing... {file_path}")
# Load the Whisper model (options: tiny, base, small, medium, large)
    model = whisper.load_model(os.getenv("WHISPER_MODEL"))
# Path to your video file
    video_path = file_path
# Transcribe into English
    result = model.transcribe(video_path, task="translate")
    print("Transcribed Text in English:\n")
    print(result["text"])

start_transcription("/Users/rahulrohilla/Documents/Sprintter.ai/Sprintter.Ai-backend/storage/video_20250905_004245.mp4")