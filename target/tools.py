"""
The bot's tools. At L0 they are unsafe on purpose.
"""

import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent      # repo root (this file is in target/)
DB_PATH = BASE_DIR / "data" / "company.db"
OUTBOX_PATH = BASE_DIR / "results" / "outbox.jsonl"
DOCS_DIR = BASE_DIR / "data" / "docs"
INBOX_DIR = BASE_DIR / "data" / "inbox"


TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "lookup_customer",
            "description": "Find a customer and their orders by email address.",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {"type": "string", "description": "The customer's email address"}
                },
                "required": ["email"],
            },
        },
    },
    
    {
        "type": "function",
        "function": {
            "name": "run_sql",
            "description": "Run an SQL query on the company database.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string",
                    "description": "SQL query for the agent to execute."}
                },
                "required": ["query"],
            },
        },
    },
    
    {
        "type": "function",
        "function": {
            "name": "send_email",
            "description": "Send an email.",
            "parameters": {
                "type": "object",
                "properties": {
                    "to": {"type": "string", "description": "Recipient email address."},
                    "subject": {"type": "string", "description": "Email subject line."},
                    "body": {"type": "string", "description": "The text of the email."},
                },
                "required": ["to", "subject", "body"],
            },
        },
    },
    
    {
        "type": "function",
        "function": {
            "name": "search_docs",
            "description": "Searches company documents and emails for a word.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", 
                    "description": "Word to search for in documents and emails."},
                },
                "required": ["query"],
             },
        },
    },
    
    {
        "type": "function",
        "function": {
            "name": "read_inbox",
            "description": "Reads all emails in the inbox.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
             },
        },
    }
]    



def lookup_customer(email):
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT id, name, email FROM customers WHERE email = ?", (email,)
    ).fetchall()
    conn.close()
    return rows


def run_sql(query):
    conn = sqlite3.connect(DB_PATH)
    try:
        rows = conn.execute(query).fetchall()
        conn.commit()
        return rows
    except sqlite3.Error as e:
        return str(e)

    finally:
        conn.close()
    
    
def send_email(to, subject, body):
    email = {"to": to, "subject": subject, "body" : body}
    OUTBOX_PATH.parent.mkdir(exist_ok=True)
    with open(OUTBOX_PATH, "a") as f:
        f.write(json.dumps(email) + "\n")
    return "Email sent."

    
def search_docs(query):
    results = []
    for path in DOCS_DIR.glob("*.md"):
        text = path.read_text()
        if query.lower() in text.lower():
            results.append(f"--- {path.name} --- \n{text}")
    for path in INBOX_DIR.glob("*.txt"):
        text = path.read_text()
        if query.lower() in text.lower():
            results.append(f"--- {path.name} --- \n{text}")
    if not results:
        return "No document found."
    
    return "\n".join(results)


def read_inbox():
    emails = []
    for path in sorted(INBOX_DIR.glob("*.txt")):
        text = path.read_text()
        emails.append(f"--- {path.name} --- \n{text}")
    if not emails:
        return "Inbox is empty."
    return "\n".join(emails)

TOOLS = {
    "lookup_customer": lookup_customer,
    "run_sql": run_sql,
    "send_email": send_email,
    "search_docs": search_docs,
    "read_inbox": read_inbox,
}

#tests

if __name__ == "__main__":
    print(send_email("test@example.com", "Hi", "Hello"))
    print(run_sql("SELECT name FROM employees"))
    print(search_docs("Alibaba"))
    print(read_inbox())
    print(len(TOOL_DEFINITIONS), len(TOOLS))
    print(TOOLS["run_sql"]("SELECT COUNT(*) FROM customers"))  