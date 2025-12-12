from state import FoodState
from llm import get_llm

llm = get_llm()

async def sustainability_agent(state: FoodState) -> dict:
    nutrition = state.get("nutrition_advice", "")
    constraints = state.get("constraints", "")

    prompt = f"""
You are a Sustainability Agent (FoodTech).
Constraints: {constraints}
Nutrition advice:
{nutrition}

Task:
- Suggest 3 swaps to reduce carbon footprint (e.g., beef -> legumes).
- Mention seasonality/local angle for Paris/France if relevant.
Return as bullet points.
"""
    resp = await llm.ainvoke(prompt)
    return {"sustainability_advice": resp.content}
