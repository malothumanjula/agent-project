import ollama

def evalution_agent(details):
    """
    Chooses the best AI solution from the research output.
    """

    print("Evaluation agent started...")

    try:
        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": f"""
You are an expert AI business advisor.

From the following AI business solutions, choose the BEST one.

Solutions:
{details}

Provide:
1. Best solution
2. Why it is the best
3. Expected impact on the business
"""
                }
            ]
        )

        print("Evaluation completed.")

        return response["message"]["content"]

    except Exception as e:
        return f"Error in evaluation agent: {e}"