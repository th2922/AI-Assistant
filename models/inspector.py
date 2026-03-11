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

def get_chat_response(image: Image.Image, history: list) -> str:
    model = genai.GenerativeModel("gemini-2.5-flash")
    
    # We use model.start_chat() to properly handle history
    chat = model.start_chat()
    
    # Replay all previous history in the chat session
    for i, msg in enumerate(history):
        role = "user" if msg["role"] == "user" else "model"
        
        # We only actually need to "play back" previous messages that are not the current one
        # The last message is the current prompt, so we handle it outside the loop
        if i < len(history) - 1:
            parts = [msg["content"]]
            # Include the image in the VERY first user message of the history
            if i == 0 and role == "user":
                parts.append(image)
                
            # Simulate historical messages by formatting them as History objects
            chat.history.append({
                "role": role,
                "parts": parts
            })
            
    # Send the current prompt
    current_msg = history[-1]
    last_parts = [current_msg["content"]]
    
    # In case the history is ONLY the new message (first turn)
    if len(history) == 1:
        last_parts.append(image)
        
    response = chat.send_message(last_parts)
    return response.text