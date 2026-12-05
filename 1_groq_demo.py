import llm

model = llm.get_model("groq/openai/gpt-5.4-mini-2026-03-17")

response = model.prompt("Explain artificial intelligence in simple words")

print(response.text())
