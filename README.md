# Autonomous AI Research Agent

## 1. Project Overview

The Autonomous AI Research Agent is a Python-based AI application that can understand a user's research goal, create a step-by-step plan, select suitable tools, execute tasks, handle temporary failures, and generate a final research report.

The project uses Google's Gemini AI model for reasoning and decision-making. It uses web search to collect information and a calculator tool to perform mathematical calculations.

The main objective is to demonstrate how an AI agent can plan, make decisions, use tools, and complete tasks with minimal human supervision.

## 2. Key Features

- **Autonomous Planning:** Understands the user's goal and creates a step-by-step execution plan.
- **AI-Based Decision Making:** Uses Gemini to select the appropriate tool for each task.
- **Web Search:** Searches online sources to collect relevant information.
- **Calculator:** Performs mathematical calculations safely.
- **Error Handling:** Detects tool failures and retries failed operations.
- **Failure Recovery:** Can recover from a temporary tool failure.
- **Report Generation:** Generates a structured Markdown research report with findings, calculations, sources, and limitations.
- **Execution Status:** Displays whether the task completed successfully or partially.

## 3. Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- DuckDuckGo Search (DDGS)
- Python AST module
- python-dotenv

## 4. Project Structure

```text
autonomous-ai-research-agent/
│
├── tools/
│   ├── __init__.py
│   ├── web_search.py
│   └── calculator.py
│
├── agent.py
├── main.py
├── config.py
├── test_gemini.py
├── test_calculator.py
├── test_search.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 5. How It Works

1. The user enters a research goal.
2. Gemini understands the goal and creates a plan.
3. The agent examines each step and selects the appropriate tool.
4. The selected tool executes the task.
5. If a tool fails, the agent retries the operation.
6. The agent collects the results and generates a final research report.
7. The agent displays the final execution status.



## Architecture Diagram

```mermaid
flowchart TD
    A["User Research Goal"] --> B["Main Application"]
    B --> C["Autonomous AI Agent"]
    C --> D["Gemini AI Planner"]
    D --> E["Create Execution Plan"]
    E --> F["Gemini Tool Selection"]
    F --> G{"Select Tool"}

    G -->|Web Search| H["Web Search Tool"]
    G -->|Calculation| I["Calculator Tool"]
    G -->|No Tool| J["Continue"]

    H --> K["Collect Results"]
    I --> K
    J --> K

    K --> L{"Execution Successful?"}
    L -->|No| M["Retry Operation"]
    M --> F
    L -->|Yes| N["Collect Observations"]

    N --> O["Gemini Report Generator"]
    O --> P["Final Research Report"]
```


## 6. Installation and Setup

### Prerequisites

- Python 3.10 or above
- Google Gemini API key
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd autonomous-ai-research-agent
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the API key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never upload your actual `.env` file or API key to GitHub.

### Step 6: Run the application

```bash
python main.py
```

Enter a research goal when prompted.

## 7. Sample Research Goal

```text
Research the latest developments in Artificial Intelligence
and calculate the percentage growth from 100 to 150.
```

The agent creates a plan, searches the web, performs the calculation, and generates a final report.

## 8. Error Handling and Testing

A temporary web search timeout was deliberately simulated during testing.

The agent detected the error, retried the operation, and successfully recovered when the next attempt worked.

The calculator was also tested with normal mathematical expressions and division by zero.

## 9. Limitations

- Search results depend on internet availability and the external search service.
- Search results may contain incomplete or outdated information.
- The agent uses search result snippets and does not independently verify every source.
- The current version supports web search and basic mathematical calculations.
- The agent is a prototype and is not intended for production-critical research.

## 10. Future Improvements

- Integrate additional tools and APIs.
- Improve source verification and information accuracy.
- Add persistent memory for previous research tasks.
- Support more complex multi-step workflows.
- Generate downloadable PDF and JSON reports.

## 11. Conclusion

This project demonstrates the basic working of an autonomous AI agent using planning, reasoning, tool selection, execution, error handling, and report generation. It provides a foundation for building more advanced agentic AI applications.
