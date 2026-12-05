
from dotenv import load_dotenv
from groq import Groq
import os

# Step 1: Load .env file
load_dotenv()

# Step 2: Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API key not found in .env")

# Step 3: Connect to Groq
client = Groq(api_key=api_key)

# Step 4: Select model
model = "openai/gpt-oss-120b"

# Step 5: System instruction
tutor_rule = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

# Step 6: First API call
response_1 = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": tutor_rule},
        {"role": "user", "content": "What is a Python list?"}
    ]
)

print("Call 1 (list):")
print(response_1.choices[0].message.content)
print("-" * 40)

# Step 7: Second API call
response_2 = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": tutor_rule},
        {"role": "user", "content": "What is a Python dictionary?"}
    ]
)

print("Call 2 (dictionary):")
print(response_2.choices[0].message.content)
print("-" * 40)
