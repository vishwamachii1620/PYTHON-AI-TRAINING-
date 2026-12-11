# Python & Generative AI Training – Day 1 to Day 4

A practical learning journey covering Python programming, Large Language Models (LLMs), Prompt Engineering, Retrieval-Augmented Generation (RAG), and Model Context Protocol (MCP).

## Overview

This training covers four important stages of Generative AI development through practical Python exercises and projects.

| Day | Topic | Technologies |
|---|---|---|
| Day 1 | Python & Groq API – LLM Fundamentals | Python, Groq API, REST API, JSON |
| Day 2 | Prompt Engineering | Zero-shot, Few-shot, JSON |
| Day 3 | Retrieval-Augmented Generation (RAG) | Python, Groq, FAISS, Sentence Transformers |
| Day 4 | MCP & AI Agents | Python, Groq, Kaggle MCP, MCP SDK |

---

## Day 1 – Python & Groq API: LLM Fundamentals

### Topics Covered
- Python fundamentals
- Python lists and dictionaries
- Groq API integration
- API key configuration
- LLM message responses
- Multi-turn AI conversations
- REST API requests
- JSON response handling
- Introduction to Transformer architecture

### Practical Files
- `1_groq_demo.py`
- `2_groq_message_response.py`
- `3_groq_chat.py`
- `request_api.py`

### Learning Outcome

Learned how to connect Python applications with Groq-hosted LLMs, send prompts, receive responses, and maintain conversations.

---

## Day 2 – Prompt Engineering & Support-Ticket Classification

### Topics Covered
- Prompt engineering fundamentals
- Zero-shot prompting
- Few-shot prompting
- JSON prompting
- Support-ticket classification
- Classification rules
- JSON validation using Python

### Practical Project

**AI Support-Ticket Classifier**

Classify customer tickets into three categories:

1. Billing
2. Account Access
3. Needs Review

### Evaluation

| Technique | Sample Result |
|---|---|
| Zero-shot | 5/5 |
| Few-shot | 5/5 |
| JSON validation | 5/5 |

Note: These are illustrative expected results, not independently verified live model measurements.

### Learning Outcome

Learned how to control LLM responses using instructions and examples, generate structured JSON, and validate model output using Python.

---

## Day 3 – Retrieval-Augmented Generation (RAG)

### Topics Covered
- Introduction to RAG
- Document chunking
- Text embeddings
- Sentence Transformers
- Keyword retrieval
- Vector retrieval
- FAISS vector indexing
- Top-K retrieval
- Grounded LLM responses
- RAG evaluation

### Technologies
- Python
- Groq API
- Sentence Transformers
- FAISS
- NumPy
- Kaggle Notebook

### Practical Project

**Company Policy Question-Answering System**

Three sample policies:

| Policy ID | Policy |
|---|---|
| POL-01 | Duplicate Billing Policy |
| POL-02 | Subscription Cancellation Policy |
| POL-03 | Account Lock Policy |

The system retrieves relevant company policy information and generates answers using the Groq LLM.

### Learning Outcome

Learned how to retrieve relevant documents using keyword and vector search and generate answers based on retrieved evidence.

---

## Day 4 – MCP & AI Agents with Kaggle

### Topics Covered
- Model Context Protocol (MCP)
- MCP client and server
- Kaggle MCP integration
- Tool discovery
- Tool filtering
- LLM function calling
- External tool execution
- AI agent architecture

### Technologies
- Python
- Groq API
- Kaggle Notebook
- MCP Python SDK
- httpx2
- Kaggle Secrets

### Practical Project

**KaggleMind – LLM + MCP + Kaggle Agent**

The project connects a Groq-hosted LLM with Kaggle's remote MCP server.

Main workflow:

1. Initialize Groq.
2. Connect to Kaggle MCP.
3. Discover available tools.
4. Filter selected read-only tools.
5. Convert MCP tool schemas into Groq function definitions.
6. Allow the LLM to request tools.
7. Execute permitted tool calls.
8. Return tool results to the LLM.

### Verified Output

- Kaggle MCP connection successful.
- MCP initialization successful.
- Tool discovery completed.

Note: Successful live dataset search through the complete Groq agent has not yet been verified in the supplied output.

### Learning Outcome

Learned how LLM applications can discover and interact with external tools through MCP.

---

## Combined Skills Learned

- Python Programming
- Generative AI
- Large Language Models
- Groq API Integration
- Prompt Engineering
- REST API and JSON
- Retrieval-Augmented Generation
- Text Embeddings
- Vector Search
- FAISS
- Model Context Protocol
- AI Agent Development
- Function Calling
- Kaggle Integration
- Git and GitHub

---

## Training Progression

**Day 1:** Connect Python with LLMs.

**Day 2:** Control LLM responses using prompts.

**Day 3:** Retrieve information and generate grounded answers.

**Day 4:** Connect LLMs with external tools using MCP.

---

## Conclusion

Through these four days of practical training, I explored the fundamentals of Generative AI and developed an understanding of how modern AI applications work.

The learning journey progressed from basic LLM API integration to prompt engineering, RAG-based knowledge retrieval, and MCP-powered AI agents.

These concepts provide a foundation for developing real-world Generative AI applications, LLM-powered systems, and intelligent AI agents.

---

**Primary Language:** Python  
**Training Focus:** Generative AI | LLM | RAG | MCP | AI Agents
