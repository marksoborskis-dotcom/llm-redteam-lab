"""The agent loop: model -> tool call -> model -> ... -> final answer.

TODO (week 3):
- Send the conversation and the tool definitions to the model.
- If the model asks for a tool, run it and add the result to the conversation.
- Loop until the model answers in plain text (add a max-steps limit).
- Apply the defences for the current DEFENCE_LEVEL at the right points.
"""
