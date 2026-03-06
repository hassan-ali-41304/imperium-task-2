import ollama

response = ollama.chat(
    model="gemma:2b",
    messages=[
        {"role": "user", "content": "Explain AI in one sentence"}
    ]
)

print(response["message"]["content"])