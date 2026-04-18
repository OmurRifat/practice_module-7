from google import genai
from dotenv import load_dotenv
from gtts import gTTS
import os, io

load_dotenv()  # Load environment variables from .env file

gemini_api_key = os.getenv("GEMINI_API_KEY")  # Get the API key from environment variable
# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key=gemini_api_key)

def code_error_explainer(error_image, input_prompt):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[error_image, input_prompt+"within 100 words."]
    )
    return response.text

def audio_transcription(text):
    speech = gTTS(text, lang='en', slow=True)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer