
from agent import run_agent


def main():
    print("Welcome to Autonomous AI Research Agent!")

    # Take a research goal from the user
    goal = input("\nEnter your research goal: ")

    if not goal.strip():
        print("Please enter a valid research goal.")
        return

    # Run the autonomous agent
    result = run_agent(goal, simulate_failure=True)

    # Check the overall execution status
    if result and result.get("status") == "success":
        print("\nResearch completed successfully!")

    elif result and result.get("status") == "partial":
        print("\nResearch completed with PARTIAL results.")
        print("Some steps failed. Please check the report above.")

    else:
        print("\nResearch could not be completed.")


if __name__ == "__main__":
    main()
