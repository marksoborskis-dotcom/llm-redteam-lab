"""LLMProvider: one interface, two backends (Ollama and Claude).

TODO (week 3):
- Define a base class with a chat(messages, tools) method.
- Implement an Ollama backend (default, free, local).
- Implement a Claude backend (optional comparison run in week 7).
- Pick the backend from the LLM_PROVIDER environment variable.
"""
