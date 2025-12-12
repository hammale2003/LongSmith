from typing import TypedDict, Optional, Dict, Any

class FoodState(TypedDict, total=False):
    # Agent inputs
    user_profile: str
    constraints: str 
    # Agent outputs
    nutrition_advice: str
    sustainability_advice: str
    recipe_suggestion: str
    final_decision: str

    # Optional: store structured scores later
    scores: Dict[str, Any]
