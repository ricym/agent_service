from app.llm import get_llm
from langchain.agents import create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate
from app.tools.faq_tool import faq_search

llm = get_llm()

tools = [faq_search]

prompt = ChatPromptTemplate.from_messages([
    ("system", "You answer FAQ questions"),
    ("placeholder", "{messages}")
])

agent = create_openai_tools_agent(llm, tools, prompt)