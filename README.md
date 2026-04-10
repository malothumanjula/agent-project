Agentic AI Project
Agentic AI Project Generator

An Agentic AI system that generates, researches, and evaluates AI project ideas for different industries.
This project uses multiple AI agents, a local LLM via Ollama, and a Gradio UI for interaction.

Problem Statement
Finding suitable AI project ideas for a specific industry is difficult and time-consuming.
Users must manually search, research, and compare multiple ideas.
Evaluating which idea is the best and most feasible can be challenging.
There is a need for a system that can automatically generate, research, and evaluate AI project ideas efficiently.
Project Overview

This project demonstrates how multiple AI agents collaborate to solve a problem.

The system takes an industry as input and performs the following steps:

Idea Agent

Generates multiple AI project ideas for the selected industry.

Research Agent

Analyzes the generated ideas and provides detailed explanations, feasibility analysis, and possible applications.

Evaluation Agent

Uses a local LLM (via Ollama) to evaluate all ideas and select the best project idea.

The final output includes:

Best AI project idea
Justification
Expected business impact
Technologies Used
Python
FastAPI – Backend API framework
Gradio – Interactive user interface
Ollama – Run local LLM models
Llama3 – Language model for evaluation
Agent-based architecture
Project Folder Structure
Agentic-project/
│
├── backend/
│   ├── idea_agent.py
│   ├── research_agent.py
│   ├── evalution_agent.py
│   ├── main.py
│   ├── chatbot_ui.py
│   └── mcp_server.py
│
├── frontend/
│
├── database/
│
├── requirements.txt
└── README.md
How to Run the Project
1. Clone the repository
git clone https://github.com/your-username/agentic-ai-project.git
cd agentic-ai-project
2. Install dependencies
pip install fastapi gradio ollama
3. Download the LLM model
ollama pull llama3
4. Run the project
cd backend
python main.py
5. Open in browser
http://localhost:7860

Enter an industry name to generate and evaluate AI project ideas.

Screenshots of Gradio UI
Full Pipeline Interface
<img src="https://github.com/user-attachments/assets/a90a278c-c4dd-4119-ab2d-83b63294fd65" width="900">
Generated Results
<img src="https://github.com/user-attachments/assets/caf269ac-d6da-40b7-b400-970650486deb" width="900">
Agent Architecture
<img src="https://github.com/user-attachments/assets/f0143d5d-68d4-4d6a-99b7-ac0c638da532" width="700">
Main Commands to Push Project to GitHub
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/username/repository-name.git
git branch -M main
git push -u origin main

I used only 2 commits to push the complete project to GitHub.
