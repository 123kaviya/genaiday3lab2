from langgraph.graph import StateGraph
from state import GraphState
from sentiment import sentiment_node
from router import route_decision
from handlers import (
    positive_handler,
    neutral_handler,
    negative_handler,
    fallback_handler
)

# Create graph
graph = StateGraph(GraphState)

# Nodes
graph.add_node("sentiment", sentiment_node)
graph.add_node("positive", positive_handler)
graph.add_node("neutral", neutral_handler)
graph.add_node("negative", negative_handler)
graph.add_node("fallback", fallback_handler)

# Entry
graph.set_entry_point("sentiment")

# Routing
graph.add_conditional_edges(
    "sentiment",
    route_decision,
    {
        "positive": "positive",
        "neutral": "neutral",
        "negative": "negative",
        "fallback": "fallback"
    }
)

# End
graph.add_edge("positive", "__end__")
graph.add_edge("neutral", "__end__")
graph.add_edge("negative", "__end__")
graph.add_edge("fallback", "__end__")

# THIS MUST EXIST
app = graph.compile()