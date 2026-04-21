from langgraph.graph import StateGraph
from state import GraphState
from nodes import llm_node, formatter_node

def build_graph():
    builder = StateGraph(GraphState)

    builder.add_node("llm", llm_node)
    builder.add_node("formatter", formatter_node)

    builder.set_entry_point("llm")
    builder.add_edge("llm", "formatter")
    builder.set_finish_point("formatter")

    return builder.compile()
