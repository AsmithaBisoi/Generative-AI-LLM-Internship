Multi-Agent Research System using CrewAI

Project Overview

This project demonstrates a multi-agent research workflow using CrewAI and a Groq-hosted Large Language Model (LLM).

Three specialized AI agents collaborate to research a topic, summarize the findings, and generate a structured research report.

Technologies Used

- Python
- CrewAI
- Groq API
- OpenAI GPT-OSS-20B (via Groq)
- Google Colab

AI Agents

1. Research Analyst: Identifies important facts, applications, benefits, and challenges.
2. Research Summarizer: Organizes and summarizes the research findings.
3. Report Writer: Generates a structured report with an introduction, key findings, benefits, challenges, and conclusion.

Workflow

1. Configure the Groq API key securely using Google Colab Secrets.
2. Initialize the LLM.
3. Create three specialized CrewAI agents.
4. Assign a task to each agent.
5. Execute the tasks sequentially using CrewAI.
6. Generate the final research report.

Execution

The multi-agent workflow was successfully executed in Google Colab using asynchronous execution.

Project Files

- "Multi_Agent_System_CrewAI.ipynb" – Complete implementation and execution.

Result

All three agents successfully completed their assigned tasks, and the CrewAI workflow generated a final research report.