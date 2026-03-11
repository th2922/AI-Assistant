import traceback
from PIL import Image
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel('gemini-2.5-flash')
img = Image.new('RGB', (100, 100))

print("Testing direct content generation...")
try:
    res = model.generate_content(["What is this?", img])
    print(res.text)
except Exception as e:
    print(f"Failed direct content: {e}")

print("\nTesting chat generation...")
try:
    chat = model.start_chat()
    res = chat.send_message(["What is this?", img])
    print(res.text)
except Exception as e:
    traceback.print_exc()
