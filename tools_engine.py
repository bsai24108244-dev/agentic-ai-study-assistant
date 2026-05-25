class CalculatorTool:
    def calculate(self, expression):
        try:
            expression = expression.lower().replace("x", "*")
            result = eval(expression)
            return f"Answer: {result}"
        except:
            return "Invalid input. Please enter a valid math expression."