question = TICKETS[0]

hits = CHUNKS  # DEMO: all five policies
# hits = [POLICY_BY_ID["POL-01"]]
# hits = [POLICY_BY_ID["POL-03"]]  # DEMO: wrong evidence

prompt = build_rag_prompt(question, hits)
print(prompt)
print("\nLLM answer:", ask_llm(GROUNDED_SYSTEM_PROMPT, prompt, max_new_tokens=120))