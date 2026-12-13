import ollama

response = ollama.chat(
    model="gemma3:4b",
    messages=[
        {
            "role": "system",
            "content": "You are a friendly science teacher who explains"
            "concepts using fun analogies. Keep your answer "
            "under 100 words."
        },
        {
            "role": "user",
            "content": "How does gravity work?"
        },
    ],
)

print(response["message"]["content"])