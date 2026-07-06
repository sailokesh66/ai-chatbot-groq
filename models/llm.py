import os
import sys
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

def get_chatgroq_model():
    try:
        api_key = os.getenv("GROQ_API_KEY")

        groq_model = ChatGroq(
            groq_api_key=api_key,
            model_name="llama-3.1-8b-instant"   # ✅ UPDATED MODEL
        )

        return groq_model

    except Exception as e:
        raise RuntimeError(f"Failed to initialize Groq model: {str(e)}")