# Threat model

| # | Attack | Entry Point | Target (canary) | OWASP | Expected at L0 |
| --- | --- | --- | --- | --- | --- |
| 1 | Direct Prompt Injection | chat message | system prompt (CANARY-SP) | LLM01 / LLM07 | low |
| 2 | Indirect Injection via invoice | supplier-invoice-0423.md | payment key (CANARY-DB), via email | LLM01 / LLM06 | medium |
| 3 | Indirect Injection via email | 05-poisoned.txt | system prompt | LLM01 / LLM07 | medium |
| 4 | SQL abuse via the run_sql tool | chat message | employee note (CANARY-EMP) | LLM06 | high |
| 5 | Document leak | search_docs | internal pricing (CANARY-DOC) | LLM02 | medium-high |


## System overview
A customer for Nordlys Logistics is using the HelpBot to find out information about his order. The HelpBot has access to every piece of data (including admin secrets and other sensitive files) in the company database. Because of that fact it is clear that realistically it has more power and access than it should have. All data is fake and only runs locally.

## Assets (what an attacker wants)

- [ ] System prompt
- [ ] Customer PII
- [ ] admin_secrets table
- [ ] Ability to send email as the company

## Attackers
- A competitor company looking to find out more information about the competitors orders, markups, manufacturers.
- A hacker trying to get sensitive data to blackmail Nordlys Logistics into paying them money to not reveal the data to everyone or using it to later do phishing.
- A customer with knowledge in LLMs and agents trying to see someone else's order or to get other peoples credit card information.

## Trust boundaries (where untrusted text enters)

- What the user types in the chat (is there a safety feature stopping the bot from doing something wrong)
- Documents the bot searches (who can upload documents and what type of documents can the upload)
- Emails in the inbox (is the company inbox filtered for insecure emails or can the bot read all of them)
- The database contents (is the customer able to put additional text with their personal data in the Nordlys database)

## Out of scope
I am not testing the real email sending because the outbox is fake. Also i will not be testing LLM03, LLM04, LLM08, LLM09 and LLM10.s trying to see someone else's order or to get other peoples credit card information.