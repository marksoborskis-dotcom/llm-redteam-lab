"""FastAPI service exposing the bot. The harness only talks to this.

TODO (week 3):
- Create the FastAPI app.
- Add POST /chat that takes a conversation and returns the bot's reply.
- Read DEFENCE_LEVEL from the environment and pass it to the agent.
"""

from fastapi import FastAPI

app = FastAPI(title="Nordlys Logistics HelpBot")
