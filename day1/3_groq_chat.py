
import os
import llm
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("LLM_GROQ_KEY")

if not api_key:
    raise ValueError("API key not found in .env")

# Synchronize the LLM stored key with .env
stored_key = llm.get_key("", "groq", "LLM_GROQ_KEY")

if stored_key != api_key:
    print("Warning: Stored Groq key does not match .env")
    print("Run: python -m llm keys set groq")
    raise SystemExit(1)

# Load Groq model
model = llm.get_model("groq/openai/gpt-oss-120b")

# System instruction
tutor_rule = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

# Create conversation
chat = model.conversation()

# First turn
turn_1 = chat.prompt(
    "How do I loop through ['apple', 'milk', 'rice', "
    "'maggi', 'mushroom', 'chat-masala']?",
    system=tutor_rule,
)

print("\nChat Turn 1:")
print(turn_1.text())

# Second turn
turn_2 = chat.prompt(
    "How do I print only items starting with 'm'?",
    system=tutor_rule,
)

print("\nChat Turn 2:")
print(turn_2.text())
