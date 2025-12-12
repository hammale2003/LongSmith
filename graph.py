from langgraph.graph import StateGraph, END
from state import FoodState

from agents.nutrition_agent import nutrition_agent
from agents.sustainability_agent import sustainability_agent
from agents.recipe_agent import recipe_agent
from agents.coordinator_agent import coordinator_agent

def build_app():
    graph = StateGraph(FoodState)

    graph.add_node("nutrition", nutrition_agent)
    graph.add_node("sustainability", sustainability_agent)
    graph.add_node("recipe", recipe_agent)
    graph.add_node("coordinator", coordinator_agent)

    graph.set_entry_point("nutrition")
    graph.add_edge("nutrition", "sustainability")
    graph.add_edge("sustainability", "recipe")
    graph.add_edge("recipe", "coordinator")
    graph.add_edge("coordinator", END)

    return graph.compile()
