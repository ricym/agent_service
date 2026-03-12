from langgraph.graph import StateGraph, END
from app.graph.nodes import classify_node, ticket_node, sql_node, guide_node
from app.graph.state import AgentState

def router(state):
    intent = state.get("intent")
    if intent == "服务器报错":
        return "ticket"
    elif intent in ["数据修改", "数据查询"]:
        return "sql"
    else:
        return "guide"

def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("classify", classify_node)
    graph.add_node("ticket", ticket_node)
    graph.add_node("sql", sql_node)
    graph.add_node("guide", guide_node)
    graph.set_entry_point("classify")
    graph.add_conditional_edges("classify", router, {"ticket":"ticket","sql":"sql","guide":"guide"})
    graph.add_edge("ticket", END)
    graph.add_edge("sql", END)
    graph.add_edge("guide", END)
    return graph.compile()