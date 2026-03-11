import google.generativeai as genai
from PIL import Image
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def analyze_vehicle(image: Image.Image) -> str:
    model = genai.GenerativeModel("gemini-2.5-flash")
    
    prompt = """
    You are an expert AI Vehicle Inspection Assistant.
    Analyze this vehicle image carefully and respond EXACTLY in this format:

    Vehicle Issue Detected:
    (Describe visible damage or issues)

    Possible Causes:
    - Cause 1
    - Cause 2
    - Cause 3

    Recommended Spare Parts:
    - Part 1
    - Part 2

    Recommended Action:
    (What the user should do)

    Confidence Level:
    Low / Medium / High
    """
    
    response = model.generate_content([prompt, image])
    return response.text