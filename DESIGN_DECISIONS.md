# Design Decisions – Autonomous AI Research Agent

## 1. Design Decisions

- **Gemini AI:** Selected for understanding user goals, creating execution plans, choosing tools, and generating research reports.
- **Python:** Used because it supports AI integration, tool development, and error handling.
- **DuckDuckGo Search:** Used to retrieve information from online sources.
- **Calculator Tool:** Developed using Python's AST module to safely evaluate basic mathematical expressions.
- **Retry Mechanism:** Added to handle temporary tool failures automatically.
- **Modular Structure:** Separated tools and agent logic to make the project easier to understand, test, and maintain.

## 2. Limitations

- Web search depends on internet availability and the external search service.
- Search snippets may not contain complete or fully verified information.
- The current version supports only web search and basic calculations.
- Gemini API usage depends on API availability and applicable usage limits.

## 3. What I Would Do Differently

If I had more time, I would:

- Add more tools, such as weather, news, and data analysis.
- Improve source verification and fact-checking.
- Add memory to retain useful information from previous tasks.
- Save reports in PDF and JSON formats.
- Improve testing with more failure scenarios.

## 4. Conclusion

This project helped me understand how an autonomous AI agent can plan tasks, make decisions, use external tools, handle errors, and generate structured results. It also provided practical experience with AI integration and agentic workflows.