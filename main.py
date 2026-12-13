import os
from fastapi import FastAPI, Form
from groq import Groq
import edge_tts

app = FastAPI()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

@app.get("/")
def home():
    return {"status": "Movie Recap Backend is Running!"}

@app.post("/generate-recap")
async def generate_recap(movie_name: str = Form(...), language: str = Form("English")):
    prompt = f"Write an exciting, engaging 1-minute movie recap script for the movie '{movie_name}' in {language}. Write only the narration text without scene directions."
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile",
    )
    script_text = chat_completion.choices[0].message.content

    voice = "en-US-ChristopherNeural"
    audio_file = "recap_voice.mp3"
    communicate = edge_tts.Communicate(script_text, voice)
    await communicate.save(audio_file)

    return {
        "movie": movie_name,
        "script": script_text,
        "message": "Recap script leh audio siam zawh a ni!"
    }
