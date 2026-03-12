from fastapi import FastAPI
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from app.graph.builder import build_graph

app = FastAPI()
graph = build_graph()


class ChatRequest(BaseModel):
    message: str


@app.post("/chat")
def chat(req: ChatRequest):
    state = {
        "messages": [HumanMessage(content=req.message)]
    }

    result = graph.invoke(state)

    messages_out = []
    for m in result.get("messages", []):
        if hasattr(m, "content"):
            messages_out.append({"content": m.content})
        else:
            messages_out.append(m)

    return {
        **{k: result[k] for k in result if k != "messages"},
        "messages": messages_out
    }
