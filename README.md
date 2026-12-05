# 🐍 Day 1 – Python AI Training | Groq API & LLM Fundamentals

Welcome to **Day 1 of Python AI Training!**

This folder contains practical Python exercises focused on connecting Python applications with Large Language Models (LLMs) using the **Groq API**.

The goal is to understand how Python communicates with AI models, sends prompts, receives responses, and maintains conversations.

---

## 📌 Topics Covered

1. Python environment setup
2. Groq API introduction
3. API key configuration
4. Python lists and dictionaries
5. Prompt engineering basics
6. LLM message responses
7. Multi-turn AI conversations
8. REST API requests
9. JSON response handling
10. Transformer architecture – introduction

---

## 📂 Project Structure

```text
day1/
│
├── images/
│   ├── groq_message_response.webp
│   ├── groq_chat.webp
│   └── request_api.webp
│
├── .env                         # Local API key (not committed)
├── .gitignore
├── 1_groq_demo.py
├── 2_groq_message_response.py
├── 3_groq_chat.py
├── request_api.py
└── README.md
```

> **Security:** Do not upload `.env`, API keys, or your `.venv` folder to GitHub.

---

## 1. Python Environment Setup

Open the project folder in VS Code and run these commands in PowerShell.

### Create a virtual environment

```powershell
python -m venv .venv
```

### Activate it

```powershell
.\.venv\Scripts\Activate.ps1
```

### Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### Install dependencies

```powershell
python -m pip install requests python-dotenv llm llm-groq
```

### Verify installed packages

```powershell
python -m pip list
```

---

## 2. Groq API Configuration

Groq provides hosted inference for supported Large Language Models.

Website: [Groq Console](https://console.groq.com/)

1. Sign in to the Groq Console.
2. Open the API Keys section.
3. Create an API key and copy it securely.
4. Create a `.env` file in the project folder.

Add this line to `.env`:

```env
GROQ_API_KEY=your_groq_api_key
```

Load the key in Python:

```python
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
print("API Key Loaded:", bool(api_key))
```

Expected output:

```text
API Key Loaded: True
```

Never print, commit, or share the actual API key.

---

## 3. Python Lists

A Python list is an ordered, mutable collection that can store multiple values.

```python
fruits = ["apple", "banana", "cherry"]

print(fruits)
print(fruits[1])
```

Output:

```text
['apple', 'banana', 'cherry']
banana
```

Useful list operations:

- `append()` – adds an item
- `remove()` – removes an item
- `len()` – returns the number of items
- Indexing starts at `0`

---

## 4. Python Dictionaries

A dictionary stores data as key-value pairs.

```python
person = {
    "name": "Ada",
    "age": 28,
    "city": "London"
}

print(person["name"])
print(person["age"])
print(person["city"])
```

Output:

```text
Ada
28
London
```

Useful dictionary operations:

- `get()` – retrieves a value
- `keys()` – returns the keys
- `values()` – returns the values
- `items()` – returns key-value pairs

---

## 5. Groq Message Response

**File:** `2_groq_message_response.py`

This exercise sends a prompt to an AI model and displays its generated response.

Concepts covered:

- System and user messages
- Prompt construction
- LLM responses
- Python lists and dictionaries
- Message formatting

Example prompt:

```text
Explain Python Lists in simple terms.
```

The model generates an explanation based on the prompt.

---

## 6. Multi-turn AI Conversation

**File:** `3_groq_chat.py`

A multi-turn conversation allows a user to send multiple prompts while retaining earlier messages as context, provided the conversation history is included in each subsequent API request.

Example conversation:

**Chat Turn 1 – User:** Explain Python lists.

**Chat Turn 2 – User:** Explain Python dictionaries.

Important concepts:

- Conversation history
- System, user, and assistant roles
- Context retention
- Multiple API requests

Example message history:

```python
messages = [
    {
        "role": "system",
        "content": "You are an AI tutor."
    },
    {
        "role": "user",
        "content": "Explain Python lists."
    }
]
```

---

## 7. Direct Groq REST API Request

**File:** `request_api.py`

This exercise communicates directly with the Groq API using Python's `requests` library.

### Chat completions endpoint

```text
https://api.groq.com/openai/v1/chat/completions
```

### Libraries used

| Library | Purpose |
|---|---|
| `os` | Reads environment variables |
| `json` | Handles JSON data |
| `requests` | Sends HTTP requests |

### Main API components

1. **URL:** The API endpoint.
2. **Headers:** Authentication and content type.
3. **Payload:** Model name and conversation messages.
4. **POST request:** Sends data to the API.
5. **JSON response:** Contains the model's generated answer.

Example payload:

```python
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
```

The model ID must be available to your Groq account. Check Groq's model documentation for currently supported IDs.

### HTTP status codes

| Status code | Meaning |
|---|---|
| `200` | Request successful |
| `400` | Bad request |
| `401` | Unauthorized |
| `403` | Forbidden |
| `404` | Resource or endpoint not found |
| `429` | Rate limit exceeded |
| `500` | Server error |

---

## 8. What Is a Transformer?

A Transformer is a neural network architecture widely used in modern AI and Large Language Models.

It helps a model process relationships between tokens in a sequence using attention mechanisms.

For example, the word **bank** has different meanings in these sentences:

1. I deposited money in the bank.
2. I sat near the river bank.

The surrounding context helps determine the intended meaning.

Important Transformer concepts:

- Attention mechanism
- Self-attention
- Positional encoding
- Encoder and decoder
- Tokenization
- Embeddings

---

## 9. How to Run the Python Files

Activate the virtual environment, configure your API key, and run each script from the `day1` folder.

```powershell
python 1_groq_demo.py
python 2_groq_message_response.py
python 3_groq_chat.py
python request_api.py
```

Run one command at a time.

---

## 10. Output Screenshots

The following screenshots show the actual program outputs captured during the Day 1 exercises.

### Output 1 – Groq Message Response

This screenshot shows the message-response exercise explaining Python lists and dictionaries.

![Groq message response output](images/groq_message_response.webp)

### Output 2 – Multi-turn AI Chat

This screenshot shows the multi-turn chat exercise, including prompts and AI responses across two turns.

![Groq multi-turn chat output](images/groq_chat.webp)

### Output 3 – Direct Groq REST API

This screenshot shows a successful direct API request and the Transformer explanation returned by the model.

**Observed HTTP status: `200` (successful request).**

![Direct Groq REST API output](images/request_api.webp)

---

## 11. Git and GitHub

Use Git to track changes and push the Day 1 folder to your GitHub repository.

```powershell
git add day1/
git commit -m "Add Day 1 Python AI training documentation and outputs"
git push origin main
```

### Recommended `.gitignore`

```gitignore
.venv/
.env
__pycache__/
*.pyc
```

This excludes the virtual environment, secrets, and Python cache files from version control.

---

## 12. Troubleshooting

| Problem | What to check |
|---|---|
| API key not found | Check `.env`, the variable name, and `load_dotenv()` |
| HTTP `401` | Verify that the API key is valid |
| HTTP `404` | Verify the endpoint and model ID |
| HTTP `429` | Check rate limits and API usage |
| Module not found | Install the missing package in the active virtual environment |
| Virtual environment error | Activate `.venv` using the PowerShell command above |
| JSON or response parsing error | Print `response.text` to inspect the API error |

---

## 13. Learning Outcomes

After completing Day 1, you should be able to:

- Create and activate a Python virtual environment.
- Store and load API credentials securely.
- Work with Python lists and dictionaries.
- Send prompts to Groq-hosted AI models.
- Read and display model responses.
- Understand how multi-turn conversation history works.
- Make HTTP POST requests to a REST API.
- Parse JSON responses and inspect HTTP status codes.
- Explain the basic purpose of the Transformer architecture.

---

## 14. Useful Resources

- [Groq Console](https://console.groq.com/)
- [Groq API Quickstart](https://console.groq.com/docs/quickstart)
- [Groq API Reference](https://console.groq.com/docs/api-reference)
- [Python Documentation](https://docs.python.org/3/)
- [Requests Documentation](https://requests.readthedocs.io/en/latest/)
- [GitHub Documentation](https://docs.github.com/)

---

## 🎯 Day 1 Completion

**Training:** Python AI Training  
**Day:** 01  
**Focus:** Python Fundamentals + Groq API + LLM Basics  
**Tools:** Python, VS Code, Groq API, Git and GitHub  
**Practical exercises:** Groq Demo, Message Response, Multi-turn Chat, and Direct REST API Request.

**Next goal:** Explore Prompt Engineering, LLM parameters, tokenization, and advanced AI interactions.

---

⭐ *Learn by building. Practice by coding. Grow with AI.*
