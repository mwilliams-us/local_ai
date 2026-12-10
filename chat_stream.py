import ollama

stream = ollama.chat(
    model="gemma3:4b",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant. Provide detailed, "
                       "thoughtful answers."
        },
        {
            "role": "user",
            "content": "Explain how the internet works in simple terms."
        },
    ],
    stream=True,
)

for chunk in stream:
    print(chunk["message"]["content"], end="", flush=True)

print()