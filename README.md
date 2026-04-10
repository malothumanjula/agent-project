# Agentic AI Project 
Agentic AI Project Generator

An Agentic AI system that generates, researches, and evaluates AI project ideas for different industries.
This project uses multiple AI agents, a local LLM via Ollama, and a Gradio UI for interaction.

#problem statement

->Finding suitable AI project ideas for a specific industry is difficult and time-consuming.
->Users must manually search, research, and compare multiple ideas.
->Evaluating which idea is the best and most feasible can be challenging.
->There is a need for a system that can automatically generate, research, and evaluate AI project ideas efficiently.


#Project Overview

This project demonstrates how multiple AI agents collaborate to solve a problem.

The system takes an industry as input and performs the following steps:

Idea Agent – Generates AI project ideas for the selected industry.
Research Agent – Analyzes the generated ideas and adds more details.
Evaluation Agent – Uses a local LLM (via Ollama) to select the best idea and explain why it is the most suitable.

The output is the best AI project idea with justification and expected business impact.

#Technologies Used
Python
FastAPI – backend API framework
Gradio – interactive user interface
Ollama – run local LLMs
Llama3 – language model for evaluation
Agent-based architecture

#project folder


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


#How to Run

1.Clone the repository

git clone https://github.com/your-username/agentic-ai-project.git
cd agentic-ai-project

2.Install dependencies

pip install fastapi gradio ollama

3.Download the LLM model

ollama pull llama3

4.Run the project

cd backend
python main.py

5.Open in browser

http://localhost:7860
Enter an industry name to generate and evaluate AI project ideas.



#here is a sample screen shot about my gradio_ui
![UI Screenshot](<img width="1855" height="945" alt="Screenshot 2026-04-09 183030 - Copy" src="https://github.com/user-attachments/assets/a90a278c-c4dd-4119-ab2d-83b63294fd65" />
)
![UI Screenshot}.<img width="1811" height="882" alt="Screenshot 2026-04-10 103302" src="https://github.com/user-attachments/assets/caf269ac-d6da-40b7-b400-970650486deb" />

#main commands to include project in github
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/username/repository-name.git
git branch -M main
git push -u origin main

->I used to only 2 commits for my project to push in github .

#agent architecture

<img width="709" height="707" alt="image" src="https://github.com/user-attachments/assets/f0143d5d-68d4-4d6a-99b7-ac0c638da532" />


