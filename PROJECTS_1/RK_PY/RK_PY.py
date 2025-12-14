import  urllib3
from openai import OpenAI  # OpenAI Python লাইব্রেরি ব্যবহার করা হয়


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
from bs4 import BeautifulSoup

def Ans(text):
    try:
        client = OpenAI(
            api_key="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",
            base_url="https://api.groq.com/openai/v1"
        )
        response = client.responses.create(
            model="openai/gpt-oss-20b",  # বা অন্য Groq-supported model
            input=text
        )
        return response.output_text
    except Exception as e:
        return f"Error: {e}"