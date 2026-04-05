import gradio as gr
from idea_agent import generate_ideas
from research_agent import research_agent
from evalution_agent import evalution_agent

# Calling the agents
def run_agents(industry):

    ideas = generate_ideas(industry)
    research = research_agent(ideas)
    best = evalution_agent(research)

    chat_history = []
    chat_history.append(("User", industry))
    chat_history.append(("Idea Agent", ideas))
    chat_history.append(("Research Agent", research))
    chat_history.append(("Evalution Agent", best))

    return chat_history


# Gradio Interface
with gr.Blocks() as demo:

    gr.Markdown("# AI Business Solution Advisor")

    industry = gr.Textbox(label="Enter Business Industry")

    chatbot = gr.Chatbot(label="Agent Conversation")

    button = gr.Button("Generate Solution")

    button.click(
        fn=run_agents,
        inputs=industry,
        outputs=chatbot
    )

demo.launch(debug=True)