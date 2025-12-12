from graph import build_app

def main():
    app = build_app()

    result = app.invoke({
        "user_profile": "Paris, flexitarian, wants healthy + eco meals",
        "constraints": "Budget 50€/week, no peanuts, prefers quick meals"
    })

    print("\n=== FINAL DECISION ===\n")
    print(result.get("final_decision", ""))

if __name__ == "__main__":
    main()
