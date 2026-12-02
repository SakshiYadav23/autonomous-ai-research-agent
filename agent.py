
import json
import re
import time

from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL
from tools.web_search import web_search
from tools.calculator import calculate


# Connect to Gemini
client = genai.Client(api_key=GEMINI_API_KEY)


def ask_gemini(prompt):
    """Send a prompt to Gemini and return its response."""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text


def create_plan(goal):
    """Ask Gemini to create a research plan."""

    prompt = f"""
You are an autonomous research agent.

The user's research goal is:
{goal}

Create a plan with 3 to 5 simple steps.

Return ONLY valid JSON in this format:
{{
    "goal": "research goal",
    "steps": [
        "step 1",
        "step 2",
        "step 3"
    ]
}}
"""

    response = ask_gemini(prompt)

    # Extract JSON from the response
    match = re.search(r"\{.*\}", response, re.DOTALL)

    if not match:
        raise ValueError("Gemini did not return valid JSON.")

    plan = json.loads(match.group())

    if not isinstance(plan.get("steps"), list) or not plan["steps"]:
        raise ValueError("The research plan has no valid steps.")

    return plan



def choose_action(step):
    """Let Gemini decide which tool is suitable for a step."""

    from datetime import date

    current_date = date.today().isoformat()

    prompt = f"""
You are controlling an autonomous research agent.

Current date: {current_date}

Choose the best action for this step:
{step}

Available tools:
1. web_search: searches the internet for information.
2. calculator: performs mathematical calculations.
3. none: if no tool is required.

Important instructions:
- If the task asks for latest, current, or recent information,
  include the current year in the web search query.
- Prefer recent information over older historical information.
- Do not invent facts.
- Choose calculator for mathematical calculations.
- Choose none if no tool is needed.

Return ONLY JSON in this format:
{{
    "tool": "web_search",
    "input": "latest artificial intelligence developments 2026"
}}

For calculator, input must be a mathematical expression.
For none, input should be an empty string.
"""

    response = ask_gemini(prompt)
    match = re.search(r"\{.*\}", response, re.DOTALL)

    if not match:
        return {"tool": "web_search", "input": step}

    try:
        action = json.loads(match.group())

        if action.get("tool") not in ["web_search", "calculator", "none"]:
            raise ValueError("Unknown tool")

        return action

    except (json.JSONDecodeError, ValueError):
        return {"tool": "web_search", "input": step}



def execute_tool(action, simulate_failure=False):
    """Execute a tool, retry failures, and record recovery details."""

    tool = action.get("tool")
    tool_input = action.get("input", "")
    errors = []

    for attempt in range(1, 3):
        print(f"[AGENT] Tool: {tool} | Attempt: {attempt}")

        try:
            # Simulate a temporary failure on the first attempt
            if simulate_failure and attempt == 1:
                raise TimeoutError("Simulated temporary tool timeout")

            if tool == "web_search":
                result = web_search(tool_input)

            elif tool == "calculator":
                result = calculate(tool_input)

            else:
                return {
                    "success": True,
                    "result": "No tool needed.",
                    "attempts": attempt,
                    "errors": errors
                }

            if result.get("success"):
                return {
                    "success": True,
                    "result": result,
                    "attempts": attempt,
                    "recovered_after_error": len(errors) > 0,
                    "errors": errors
                }

            errors.append(result.get("error", "Unknown tool error"))

        except Exception as error:
            errors.append(str(error))
            print(f"[AGENT] Error: {error}")

        # Retry only after the first failed attempt
        if attempt == 1:
            print("[AGENT] Retrying the operation...")
            time.sleep(1)

    return {
        "success": False,
        "error": "Tool failed after 2 attempts.",
        "attempts": 2,
        "recovered_after_error": False,
        "errors": errors
    }

def run_agent(goal, simulate_failure=False):
    """Main autonomous agent workflow."""

    print("\n========== AUTONOMOUS RESEARCH AGENT ==========")
    print("\n[GOAL]", goal)

    # Step 1: Planning
    print("\n[PLANNING] Creating research plan...")

    plan = create_plan(goal)

    print("\n[PLAN]")
    for number, step in enumerate(plan["steps"], start=1):
        print(f"{number}. {step}")

    # Step 2: Execute the plan
    observations = []

    for number, step in enumerate(plan["steps"], start=1):

        print(f"\n[EXECUTING STEP {number}] {step}")

        action = choose_action(step)

        print("[DECISION]", action)

        result = execute_tool(
            action,
            simulate_failure=simulate_failure and number == 1
        )

        observations.append({
            "step": step,
            "tool": action["tool"],
            "result": result
        })

        print("[RESULT]", result)

    # Step 3: Generate final report
    print("\n[REPORT] Generating final research report...")

    report_prompt = f"""
You are a professional research analyst.

Research goal:
{goal}

Research observations:
{json.dumps(observations, indent=2)}

Create a clear Markdown report with:
1. Research objective
2. Key findings
3. Important calculations, if any
4. Sources with URLs
5. Limitations or missing information

Use only the information in the observations.
Do not invent facts or sources.
Mention when a tool failed or information could not be verified.
"""

    final_report = ask_gemini(report_prompt)

    print("\n========== FINAL REPORT ==========\n")
    print(final_report)

    
    # Check whether all steps completed successfully
    all_success = all(
        item["result"].get("success", False)
        for item in observations
    )

    status = "success" if all_success else "partial"

    print("\n[STATUS]", status.upper())

    # Return structured output
    return {
        "goal": goal,
        "plan": plan,
        "observations": observations,
        "final_report": final_report,
        "status": status
    }
