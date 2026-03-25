from langchain_core.messages import AIMessage
from app.llm import get_llm
from app.prompts.prompt import *
import json
from app.services.sql_service import get_schema
from app.services.ticket_service import create_ticket

llm = get_llm()

def _extract_content(msg):
    if isinstance(msg, dict):
        content = msg.get("content", "")
    else:
        content = getattr(msg, "content", "")

    if isinstance(content, list):
        content = "\n".join([str(c) for c in content])
    else:
        content = str(content)

    return content

def classify_node(state):
    msg = state["messages"][-1]
    question = _extract_content(msg)
    prompt = CLASSIFY_P  ROMPT + question
    result = llm.invoke(prompt)
    return {
        "intent": result.content.strip()
    }

def ticket_node(state):
    msg = state["messages"][-1]
    question = _extract_content(msg)
    prompt = TICKET_PROMPT + question
    result = llm.invoke(prompt)
    ticket = create_ticket(result.content)
    return {
        "ticket": ticket
    }

def sql_node(state):
    msg = state["messages"][-1]
    question = _extract_content(msg)
    schema = get_schema()
    prompt = SQL_PROMPT.format(
        schema=schema,
        user_request=question
    )
    result = llm.invoke(prompt)
    return {
        "sql": result.content
    }

def guide_node(state):
    msg = state["messages"][-1]
    question = _extract_content(msg)
    prompt = GUIDE_PROMPT + question
    result = llm.invoke(prompt)
    return {
        "guide": result.content
    }


def retrieve_node(state):
    # Placeholder for retrieval logic
    return {
        "retrieved_data": "This is where retrieved data would go."
    }


def retrieve_and_judge_node(state):
    msg = state["messages"][-1]
    question = _extract_content(msg)
    retrieved_data = state.get("retrieved_data", "")
    prompt = JUDGE_PROMPT.format(
        question=question,
        retrieve_data=retrieved_data
    )
    result = llm.invoke(prompt)
    intent = result.content.strip()
    return {
        "judgment": intent
    }


def retrieve_and_build_node(state):
    msg = state["messages"][-1]
    question = _extract_content(msg)
    retrieved_data = state.get("retrieved_data", "")
    prompt = BUILD_PROMPT.format(
        question=question,
        retrieved_data=retrieved_data
    )
    result = llm.invoke(prompt)
    return {
        "response": result.content
    }