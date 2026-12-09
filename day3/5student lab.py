
# ============================================================
# COMPLETE RAG EVALUATION - KAGGLE + GROQ
# ============================================================

!pip install -q groq sentence-transformers faiss-cpu

import numpy as np
import faiss

from groq import Groq
from kaggle_secrets import UserSecretsClient
from sentence_transformers import SentenceTransformer

# 1. CONNECT GROQ API
user_secrets = UserSecretsClient()
api_key = user_secrets.get_secret("vi")
client = Groq(api_key=api_key)

print("Groq connected successfully!")

# 2. DEFINE LLM FUNCTION
def ask_llm(system_prompt, user_prompt, max_new_tokens=120):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        max_tokens=max_new_tokens,
        temperature=0
    )

    return response.choices[0].message.content


# 3. CUSTOMER TICKETS
TICKETS = [
    "I was charged twice. Can I get the duplicate charge refunded?",
    "Two identical transactions hit my card yesterday. How do I get my money back?",
    "My account locked after entering the wrong password 5 times. How long until it unlocks?"
]

EXPECTED = ["POL-01", "POL-01", "POL-03"]


# 4. SAMPLE COMPANY POLICIES
# Replace these with your actual classroom policy documents.

POLICIES = [
    {
        "id": "POL-01",
        "text": """
        Duplicate Billing Policy:
        If a customer is charged twice for the same transaction,
        they can contact billing support and request an investigation.
        Confirmed duplicate charges are eligible for a refund.
        """
    },
    {
        "id": "POL-02",
        "text": """
        Subscription Cancellation Policy:
        Customers can cancel their subscription through account settings.
        Cancellation prevents future subscription renewals.
        """
    },
    {
        "id": "POL-03",
        "text": """
        Account Lock Policy:
        After five incorrect password attempts, the account is locked.
        The account automatically unlocks after 30 minutes.
        Customers can also contact support for assistance.
        """
    }
]

# 5. CREATE CHUNKS
CHUNKS = POLICIES.copy()

print("Total policy chunks:", len(CHUNKS))


# 6. KEYWORD RETRIEVAL
def keyword_retrieve(question, chunks, top_k=1):

    question_words = set(question.lower().split())
    results = []

    for chunk in chunks:

        text = chunk["text"].lower()

        score = sum(
            1 for word in question_words
            if word in text
        )

        results.append((score, chunk))

    results.sort(key=lambda x: x[0], reverse=True)

    return [
        chunk for score, chunk in results[:top_k]
        if score > 0
    ]


# 7. LOAD EMBEDDING MODEL
print("Loading embedding model...")

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# 8. CREATE VECTOR INDEX
policy_texts = [chunk["text"] for chunk in CHUNKS]

embeddings = embedding_model.encode(
    policy_texts,
    convert_to_numpy=True,
    normalize_embeddings=True
).astype("float32")

dimension = embeddings.shape[1]

VECTOR_INDEX = faiss.IndexFlatIP(dimension)
VECTOR_INDEX.add(embeddings)

print("Vector index created successfully!")


# 9. VECTOR RETRIEVAL
def vector_retrieve(question, vector_index, top_k=1):

    question_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    ).astype("float32")

    scores, indices = vector_index.search(
        question_embedding, top_k
    )

    hits = []

    for idx in indices[0]:

        if idx != -1:
            hits.append(CHUNKS[int(idx)])

    return hits


# 10. GROUNDED SYSTEM PROMPT
GROUNDED_SYSTEM_PROMPT = """
You are a helpful customer support agent for AcmeCloud.

Answer customer questions using only the supplied company policy evidence.
Do not invent policy details.

If the evidence does not contain the answer,
say that you cannot confirm the policy.

Be clear and concise.
"""


# 11. BUILD RAG PROMPT
def build_rag_prompt(question, hits):

    evidence = "\n\n".join(
        f"Policy ID: {hit['id']}\n{hit['text']}"
        for hit in hits
    )

    return f"""
Company policy evidence:

{evidence if evidence else "No relevant policy evidence found."}

Customer question:
{question}

Answer using the policy evidence above.
"""


# 12. RAG EVALUATION
TOP_K = 1
SHOW_EVIDENCE = False

for i, (question, expected) in enumerate(
    zip(TICKETS, EXPECTED), 1
):

    print("\n" + "=" * 72)
    print(f"TICKET {i}: {question}")

    retrieval_methods = [
        ("Keyword", keyword_retrieve(question, CHUNKS, TOP_K)),
        ("Vector", vector_retrieve(question, VECTOR_INDEX, TOP_K))
    ]

    for label, hits in retrieval_methods:

        ids = [h["id"] for h in hits]

        print("-" * 72)

        print(
            f"{label} | Retrieved: {ids or 'No match'} | "
            f"Expected policy present: {expected in ids}"
        )

        if SHOW_EVIDENCE:
            for hit in hits:
                print(hit["text"])

        print("\nLLM ANSWER:")

        answer = ask_llm(
            GROUNDED_SYSTEM_PROMPT,
            build_rag_prompt(question, hits),
            max_new_tokens=120
        )

        print(answer)

print("\nRAG EVALUATION COMPLETED!")
