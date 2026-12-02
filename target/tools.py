"""The bot's tools. At L0 they are unsafe on purpose.

TODO (week 3):
- lookup_customer(email)
- run_sql(query)          # raw SQL at L0, the classic mistake
- send_email(to, body)    # writes to outbox/, never sends real mail
- search_docs(query)      # searches data/docs and data/inbox
- Tool definitions (JSON schema) the model can read.
"""
