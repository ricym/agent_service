from langchain_openai import ChatOpenAI
from app.config.settings import DOUBAO_API_KEY, BASE_URL, MODEL_NAME

def get_llm():

    return ChatOpenAI(
        api_key=DOUBAO_API_KEY,
        base_url=BASE_URL,
        model=MODEL_NAME,
        temperature=0.3,
    )