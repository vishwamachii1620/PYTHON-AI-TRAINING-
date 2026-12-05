
import os
import json
import requests

url = "https://api.groq.com/openai/v1/chat/completions"

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not configured")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

payload = {
    "model": "qwen/qwen3.8-27b",
    "messages": [
        {
            "role": "system",
            "content": "You are an AI tutor."
        },
        {
            "role": "user",
            "content": "Explain Transformer in simple terms."
        }
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=payload,
    timeout=120
)

print("HTTP Status Code:", response.status_code)

if response.status_code != 200:
    print("Error Details:")
    print(response.text)
else:
    result = response.json()
    print("\nAI Response:")
    print(result["choices"][0]["message"]["content"])
