from google import genai
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
def find_error(image):
    prompt="""from the image find the mistake and explain about
    that mistake in 200 words. please make sure about the markdown"""
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [image,prompt]
    )
    return response.text

def hints(image):
    prompt = """give the hints how to fix that mistake , that is occur in that image in 100 word ,never share the correct solution,only give the hints,
    make sure about the markdown"""
    response = client.models.generate_content(
        model= "gemini-3-flash-preview",
        contents = [image,prompt]
    )
    return response.text

def solution(image):
    prompt = """give the correct solution from that image and ensure all the markdown"""
    response = client.models.generate_content(
        model= "gemini-3-flash-preview",
        contents = [image,prompt]
    )
    return response.text


