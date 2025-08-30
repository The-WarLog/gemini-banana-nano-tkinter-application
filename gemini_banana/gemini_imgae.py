from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API key not found. Please set the GENAI_API_KEY environment variable.")
client = genai.Client(api_key=api_key)

save_path = r"C:\Users\divye\OneDrive\Pictures\Saved Pictures\gemini.png"
def generate_gemini_image(prompt):
    # Ensure the API key is loaded
    
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-image-preview",
            contents=[prompt],
        )
        if not response or not response.candidates:
            print("No candidates found in the response.")
            return
    except Exception as e:
        print(f"Error generating content: {e}")
        return

   

    for part in response.candidates[0].content.parts:
        if part.text is not None:
            print(part.text)
        elif part.inline_data and part.inline_data.data:
            try:
                img = Image.open(BytesIO(part.inline_data.data))
                #img.show()
                img.save(save_path)
                print(f"Image saved at: {save_path}")
            except Exception as e:
                print(f"Error processing image: {e}")
                exit(1)

def generate_gemini_uploaded_image(img,prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash-image-preview",
            contents=[prompt, img],
        )
        if not response.candidates or not response:
            print("No candidates found in the response.")
            return
        for part in response.candidates[0].content.parts:
            if part.text is not None:
                print(part.text)
            elif part.inline_data and part.inline_data.data:
                img=Image.open(BytesIO(part.inline_data.data))
                img.save(save_path)
    except Exception as e:
        print(f"Error generating content: {e}")
        return
                
