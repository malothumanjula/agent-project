# backend_app.py
from fastapi import FastAPI
from pydantic import BaseModel
from idea_agent import generate_ideas
from research_agent import research_agent
from evalution_agent import evalution_agent  # Make sure this filename is correct!

app = FastAPI(title="Agentic Project API")

class Query(BaseModel):
    query: str

@app.post("/process")
async def process_query(data: Query):
    """
    Process a user query:
    1. Generate ideas
    2. Run research agent
    3. Evaluate to get best solution
    """
    # If your agents are CPU-bound, run them in a threadpool
    from fastapi.concurrency import run_in_threadpool

    ideas = await run_in_threadpool(generate_ideas, data.query)
    research = await run_in_threadpool(research_agent, ideas)
    best_solution = await run_in_threadpool(evalution_agent, research)

    return {
        "ideas": ideas,
        "research_results": research,
        "best_solution": best_solution
    }

if __name__ == "__main__":
    import uvicorn
    try:
        uvicorn.run(
            "backend_app:app",  # file_name:app
            host="127.0.0.1",
            port=8000,
            reload=True,        # automatically reloads on code changes
            lifespan="on",      # handles startup/shutdown events
        )
    except KeyboardInterrupt:
        print("\nServer stopped manually.")