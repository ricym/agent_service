from typing import TypedDict, List
from langchain_core.messages import BaseMessage


class AgentState(TypedDict):
    messages: List[BaseMessage]

    intent: str | None

    solution: str | None

    ticket: dict | None

    sql: str | None

    guide: str | None