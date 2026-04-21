def llm_node(state):
    query = state["query"]
    answer = f"LLM response to: {query}"
    return {**state, "answer": answer}

def formatter_node(state):
    answer = state["answer"]
    formatted = f"Final Answer: {answer}"
    return {**state, "answer": formatted}
