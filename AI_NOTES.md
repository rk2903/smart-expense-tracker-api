AI_NOTES

Summary of AI usage while building this project:

1) Which parts were AI-generated vs written by me
- I (human) initiated the project and provided the initial `app/` module files.
- I used AI assistance to: suggest and generate a small automated test script (`tests/test_api.py`), to diagnose runtime failures and propose fixes (e.g. handling corrupted `expenses.json`, serializing `date` objects), and to craft the `README.md` and `AI_NOTES.md` contents.
- I copied the `app/` module into a `src/app` package to satisfy the requested repository layout; that copying was automated but validated manually.

2) What I validated, tested, or changed in the AI's output
- Validated all generated code by running the server and executing the test script locally.
- Fixed a JSON decoding bug by repairing `expenses.json` and updating `src/app/storage.py` to handle `JSONDecodeError` and to serialize `date` with `default=str` in `json.dump` (AI suggested the approach; I reviewed and adjusted the implementation).
- Ensured `requirements.txt` contains `fastapi`, `uvicorn`, and `pydantic` so the environment installs correctly.
- Adjusted test port to `8001` to avoid common port collisions on developer machines.

3) AI suggestions I did NOT use, and why
- An AI suggestion proposed using an external DB; I chose to keep the local JSON file implementation to match the assignment constraints (no database required).
- AI suggested adding many third-party utilities for JSON handling — I avoided extra dependencies and used a small, explicit fix instead for clarity and portability.

How I used AI during the workflow
- Short debugging loops: I pasted tracebacks and asked for interpretations; AI helped identify the JSON decoding and `date` serialization issues.
- AI produced small code snippets and tests which I iterated on and validated by running the server.

If you want a more detailed changelog of the exact prompts and AI responses used, I can include them, but I avoided storing them verbatim to keep this file concise.
