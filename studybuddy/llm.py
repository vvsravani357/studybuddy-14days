
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

def get_llm(temperature=0.3):

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=temperature
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2:1b",
            temperature=temperature
        )

    else:
        raise ValueError("Unsupported LLM_PROVIDER. Choose groq or ollama.")
