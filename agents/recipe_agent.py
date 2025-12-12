from state import FoodState
from llm import get_llm

llm = get_llm()

async def recipe_agent(state: FoodState) -> dict:
    nutrition = state.get("nutrition_advice", "")
    sustain = state.get("sustainability_advice", "")
    constraints = state.get("constraints", "")

    prompt = f"""
You are a Recipe Agent.
Constraints: {constraints}

Nutrition advice:
{nutrition}

Sustainability advice:
{sustain}

Task:
- Propose 1 simple recipe (<= 30 min).
- Provide: ingredients list + steps + optional substitution.
- Keep it realistic for a student in Paris.
"""
    resp = await llm.ainvoke(prompt)
    return {"recipe_suggestion": resp.content}
