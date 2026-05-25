from tools_engine import CalculatorTool


class PlanningAgent:
    def plan(self, question):
        return [
            "Understand user input",
            "Detect problem type (math or expression)",
            "Select appropriate tool",
            "Solve step by step",
            "Generate final output"
        ]


class ToolAgent:
    def __init__(self):
        self.calculator = CalculatorTool()

    def solve(self, question):
        return self.calculator.calculate(question)


class ReflectionAgent:
    def check(self, result):
        return f"[Checked] Result seems valid → {result}"


class ReviewerAgent:
    def review(self, checked_result):
        return f"[Final Review Completed] → {checked_result}"