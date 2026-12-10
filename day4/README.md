# Day 4: LLM + MCP + Kaggle Agent

A Kaggle Notebook project that connects a Groq-hosted language model to Kaggle's remote Model Context Protocol (MCP) server.

## What is included

- `LLM_MCP_Kaggle_Agent.ipynb` — notebook for discovering Kaggle MCP tools and optionally running read-only dataset and competition searches through Groq.
- `mcp_tool_discovery.txt` — captured output confirming successful MCP initialization and tool discovery.
- `requirements.txt` — Python package names used by the notebook.

## Run the notebook

1. Open the notebook in Kaggle and enable Internet access if available.
2. Add `GROQ_API_KEY` and `KAGGLE_TOKEN` as Kaggle Secrets and grant the notebook access.
3. Run the cells from top to bottom.

Never hard-code, print, or commit API keys.

## Evidence scope

The supplied run log confirms Kaggle MCP initialization and tool discovery. It does not confirm that a Groq tool call or live dataset search completed successfully.

## Safety

The agent filters the exposed Kaggle tools to read-only dataset and competition search, list, and get operations. It excludes write actions such as uploads, metadata updates, and competition submissions.
