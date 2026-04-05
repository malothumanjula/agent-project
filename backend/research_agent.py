import ollama

def research_agent(ideas):
    """
    Takes AI ideas and provides detailed explanations.
    """

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"""
Explain the following AI business solutions in detail.

For each solution provide:
1. Explanation
2. Implementation approach
3. Benefits
4. Possible challenges

Solutions:
{ideas}
"""
            }
        ]
    )

    return response["message"]["content"]