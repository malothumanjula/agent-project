# main.py
from fastapi import FastAPI
import gradio as gr
from idea_agent import generate_ideas
from research_agent import research_agent
from evalution_agent import evalution_agent

app = FastAPI()

# Function that runs all agents
def run_pipeline(industry):
    ideas = generate_ideas(industry)
    research = research_agent(ideas)
    best = evalution_agent(research)
    return best

iface = gr.Interface(
    fn=run_pipeline,
    inputs=gr.Textbox(label="Enter Industry"),
    outputs=[
        gr.Textbox(label="Generated Ideas"),
        gr.Textbox(label="Research Analysis"),
        gr.Textbox(label="Best Project Idea")
    ],
    title="Agentic AI Project",
    description="Generate, research, and evaluate project ideas using AI agents"
)

# Start UI
if __name__ == "__main__":
    iface.launch(server_port=7860)