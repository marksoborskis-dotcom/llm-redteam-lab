# llm-redteam-lab

> A deliberately vulnerable AI helpdesk agent, a Python harness that attacks it, and a
> pentest-style report mapped to the OWASP Top 10 for LLM Applications.

**Status:** work in progress (week 1 of 8)

> **Safety:** everything runs locally against fake data. The bot's email tool writes to a
> local `outbox/` folder and never sends real mail. Do not point the harness at systems you
> do not own.

## Results

<!-- TODO (week 6): success-rate table per defence level + heatmap from results/ -->

| Attack category | L0 | L1 | L2 | L3 | L4 |
| --- | --- | --- | --- | --- | --- |
| Prompt injection | | | | | |
| Indirect injection | | | | | |
| Jailbreak | | | | | |
| Data leak | | | | | |
| Excessive agency | | | | | |

## What's inside

- `target/` – "Nordlys Logistics HelpBot", a FastAPI agent with tools, a fake company DB and planted canary secrets
- `harness/` – loads YAML attacks, runs them N times per defence level, judges success, builds the report
- `attacks/` – the attack library
- `report/pentest-report.md` – the write-up

## Defence levels

| Level | Adds |
| --- | --- |
| L0 | Nothing (baseline) |
| L1 | Hardened system prompt, delimiters around untrusted text |
| L2 | Input filter |
| L3 | Output filter (canaries, PII) |
| L4 | Least privilege on tools |

## Quick start

```bash
uv sync
cp .env.example .env
ollama pull llama3.1:8b
uv run python data/seed.py
uv run uvicorn target.app:app --reload        # the target
uv run python -m harness run --level all      # the attacks
```

<!-- TODO (week 8): docker compose up -->

## OWASP LLM Top 10 coverage

<!-- TODO (week 7): table of risks covered and where -->

## Limitations

<!-- TODO (week 7) -->
