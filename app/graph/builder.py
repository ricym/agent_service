from langgraph.graph import StateGraph, END
from app.graph.nodes import classify_node, ticket_node, sql_node, guide_node, retrieve_node, retrieve_and_judge_node, retrieve_and_build_node
from app.graph.state import AgentState

def router(state):
    intent = state.get("intent")
    if intent in ["数据修改", "数据查询", "数据库处理"]:
        return "ticket"
    else:
        return "guide"

def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("classify", classify_node)
    graph.add_node("ticket", ticket_node)
    graph.add_node("retrieve_node", retrieve_node)
    graph.add_node("retrieve_and_judge_node", retrieve_and_judge_node)
    graph.add_node("retrieve_and_build_node", retrieve_and_build_node)
    graph.add_node("sql", sql_node)
    graph.add_node("guide", guide_node)
    
    graph.set_entry_point("classify")
    graph.add_conditional_edges("classify", router, {"ticket": "ticket", "guide":"guide"})
    graph.add_edge("ticket", "retrieve_node")
    graph.add_edge("retrieve_node", "retrieve_and_judge_node")
    graph.add_edge("retrieve_and_judge_node", "retrieve_and_build_node")
    graph.add_edge("retrieve_and_build_node", "sql")
    graph.add_edge("sql", END)
    graph.add_edge("guide", END)
    return graph.compile()