import ollama

response = ollama.chat(
    model="gemma3:4b",
    messages=[
        {"role": "user", "content": "Give me a 3 step plan to escape the Matrix?"}
    ],
)

print(response["message"]["content"])