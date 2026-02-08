import google.generativeai as genai
import requests
from bs4 import BeautifulSoup

genai.configure(api_key="Api-key")
model = genai.GenerativeModel("gemini-2.5-flash")

def get_website_text(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    for script in soup(["script", "style"]):
        script.extract()

    text = soup.get_text(separator=" ")
    return " ".join(text.split())

def summarize_text(text):
    prompt = f"""
    You are an expert content analyst.

    Read the website content and provide:
    1. Main topic
    2. Key points
    3. Important facts
    4. Final short summary (3 lines)

    Website Content:
    {text[:12000]}
    """
    response = model.generate_content(prompt)
    return response.text
