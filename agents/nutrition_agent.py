from state import FoodState
from llm import get_llm

llm = get_llm()

async def nutrition_agent(state: FoodState) -> dict:
    user_profile = state.get("user_profile", "")
    constraints = state.get("constraints", "")

    prompt = f"""
You are a Nutrition Agent.
User profile: {user_profile}
Constraints: {constraints}

Task:
- Give 3 concrete nutrition guidelines for the next meal (short + actionable).
- Prefer high-protein, high-fiber if possible.
Return in bullet points.
"""
    resp = await llm.ainvoke(prompt)
    return {"nutrition_advice": resp.content}
