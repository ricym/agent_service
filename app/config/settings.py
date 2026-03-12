import os
from dotenv import load_dotenv

load_dotenv()

DOUBAO_API_KEY = os.getenv("DOUBAO_API_KEY")

BASE_URL = "https://ark.cn-beijing.volces.com/api/v3"

MODEL_NAME = "ep-20260209101247-wbxq2"