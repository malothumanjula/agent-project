import ollama

def generate_ideas(query):
    """
    Generates 5 AI solutions for a given business problem or industry.
    """
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"Generate 5 innovative AI solutions for the following business problem or industry: {query}"
            }
        ]
    )

    ideas_text = response["message"]["content"]

    return ideas_text