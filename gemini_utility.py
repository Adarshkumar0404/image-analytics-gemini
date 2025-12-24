import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure the API key
gemini_api_key = os.getenv("api")
if gemini_api_key:
    genai.configure(api_key=gemini_api_key)

def load_gemini_pro_vision_model(prompt, image):
    """
    Sends the prompt and image to the Gemini model and returns the text response.
    """
    # Check if API key was loaded successfully
    if not gemini_api_key:
        raise ValueError("API key not found! Please check your .env file.")

    # Using the model version you specified
    model = genai.GenerativeModel("gemini-2.5-flash")
    
    # Generate content
    response = model.generate_content([prompt, image])
    return response.text