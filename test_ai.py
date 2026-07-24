import ollama

print("Starting...")

response = ollama.chat(
    model="qwen3:4b",
    messages=[
        {
            "role": "user",
            "content": "Say only the word Hello."
        }
    ]
)

print("Finished!")

print(response)