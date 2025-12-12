"""Food Intelligence Multi-Agent System.

Coordinates nutrition, sustainability, and recipe agents to provide personalized food recommendations.
"""

from __future__ import annotations

from langgraph.graph import StateGraph, END
from state import FoodState
from agents.nutrition_agent import nutrition_agent
from agents.sustainability_agent import sustainability_agent
from agents.recipe_agent import recipe_agent
from agents.coordinator_agent import coordinator_agent


# Define the graph
graph = (
    StateGraph(FoodState)
    # Add all agent nodes
    .add_node("nutrition", nutrition_agent)
    .add_node("sustainability", sustainability_agent)
    .add_node("recipe", recipe_agent)
    .add_node("coordinator", coordinator_agent)
    
    # Define the flow
    .add_edge("__start__", "nutrition")
    .add_edge("nutrition", "sustainability")
    .add_edge("sustainability", "recipe")
    .add_edge("recipe", "coordinator")
    .add_edge("coordinator", END)
    
    .compile(name="Food Intelligence Agent")
)
