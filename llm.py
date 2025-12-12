import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def get_llm() -> ChatOpenAI:
    model = os.getenv("MODEL_NAME", "gpt-4o-mini")
    return ChatOpenAI(model=model, temperature=0.3)
