from state import FoodState
from llm import get_llm

llm = get_llm()

async def coordinator_agent(state: FoodState) -> dict:
    nutrition = state.get("nutrition_advice", "")
    sustain = state.get("sustainability_advice", "")
    recipe = state.get("recipe_suggestion", "")
    user_profile = state.get("user_profile", "")
    constraints = state.get("constraints", "")

    prompt = f"""
You are the Coordinator Agent (final decision maker).
User profile: {user_profile}
Constraints: {constraints}

Inputs:
[Nutrition]
{nutrition}

[Sustainability]
{sustain}

[Recipe]
{recipe}

Task:
- Output ONE final recommendation with:
  1) Dish name
  2) Why it fits (health + sustainability) in 2-3 lines
  3) A quick shopping list (max 8 items)
Keep it crisp.
"""
    resp = await llm.ainvoke(prompt)

    # Optional: add a dummy score object for later extension
    scores = state.get("scores", {})
    scores.update({"mvp": "ok"})

    return {"final_decision": resp.content, "scores": scores}
