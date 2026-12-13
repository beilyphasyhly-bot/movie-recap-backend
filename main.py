import os
from fastapi import FastAPI, Form
from google import genai
import edge_tts

app = FastAPI()

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.get("/")
def home():
    return {"status": "Movie Recap Backend is Running!"}

@app.post("/generate-recap")
async def generate_recap(movie_name: str = Form(...), language: str = Form("English")):
    prompt = f"Write an exciting, engaging 1-minute movie recap script for the movie '{movie_name}' in {language}. Write only the narration text without scene directions."
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    script_text = response.text

    voice = "en-US-ChristopherNeural"
    audio_file = "recap_voice.mp3"
    communicate = edge_tts.Communicate(script_text, voice)
    await communicate.save(audio_file)

    return {
        "movie": movie_name,
        "script": script_text,
        "message": "Recap script leh audio siam zawh a ni!"
    }
