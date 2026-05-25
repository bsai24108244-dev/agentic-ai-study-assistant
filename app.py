from core_agents import PlanningAgent, ToolAgent, ReflectionAgent, ReviewerAgent

def main():
    print("=== AI Study Assistant Agent ===")

    question = input("Enter your question: ")

    planner = PlanningAgent()
    tool = ToolAgent()
    reflector = ReflectionAgent()
    reviewer = ReviewerAgent()

    # Step 1: Planning
    plan = planner.plan(question)

    print("\n--- Planning Phase ---")
    for p in plan:
        print("•", p)

    # Step 2: Solve
    result = tool.solve(question)

    # Step 3: Reflection
    checked = reflector.check(result)

    # Step 4: Review
    final = reviewer.review(checked)

    print("\n--- Final Answer ---")
    print(final)


if __name__ == "__main__":
    main()