from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # dummy key; not needed locally
)

response = client.chat.completions.create(
    model="llama3",
    messages=[{"role": "user", "content": "Explain Sharpe ratio in one line"}],
)

print("🧠 Llama says:", response.choices[0].message.content)
