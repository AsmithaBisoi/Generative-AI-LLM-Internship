# Chain-of-Thought Reasoning Demo
# Demonstrating structured step-by-step problem solving

def solve_problem():
    print("CHAIN-OF-THOUGHT REASONING DEMO")
    print("-" * 40)

    problem = "A shop sells 5 notebooks for Rs. 20 each. What is the total cost?"

    print("\nProblem:")
    print(problem)

    steps = [
        "Step 1: Identify the number of notebooks = 5.",
        "Step 2: Identify the price of each notebook = Rs. 20.",
        "Step 3: Apply the formula: Total Cost = Quantity x Price.",
        "Step 4: Calculate: 5 x 20 = 100."
    ]

    print("\nStructured Solution:")
    for step in steps:
        print(step)

    total = 5 * 20

    print("\nFinal Answer:")
    print(f"The total cost is Rs. {total}.")

    print("\nDemo completed successfully!")


if __name__ == "__main__":
    solve_problem()
