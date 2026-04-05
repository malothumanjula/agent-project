from ollama import Client

client = Client(host="http://localhost:11434")  # default is local server

response = client.chat(
    model="llama2",
    messages=[{"role": "user", "content": "Give 5 AI project ideas for students"}]
)

print(response["message"]["content"])