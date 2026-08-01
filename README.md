Smart Expense Tracker API
Smart Expense Tracker API

A simple REST API built with FastAPI to manage personal expenses. Data is stored locally in a JSON file — no database required.

---

## 🚀 What it provides
- Add an expense (id, title, amount, category, date)
- View all expenses
- Filter expenses by category
- Calculate total expenses (overall and by category)
- Delete an expense

---

## 📁 Project layout
```
smart-expense-tracker-api/
│
├── app/                    # original module (kept for compatibility)
│   ├── main.py
│   ├── models.py
│   ├── storage.py
│   └── routes.py
│
├── src/                    # alternative package layout (src.app)
│   └── app/
│       ├── main.py
│       ├── models.py
│       ├── storage.py
│       └── routes.py
│
├── tests/
│   └── test_api.py         # small integration-style test script
├── expenses.json           # local JSON storage (created/updated by app)
├── requirements.txt
├── README.md
└── AI_NOTES.md
```

---

## ⚙️ Requirements
- Python 3.10+ (3.11 recommended)
- pip

All dependencies are listed in `requirements.txt`.

---

## 💾 Installation (exact commands)
Run these commands from the project root. These were tested on Windows and should work on other platforms with the equivalent shell commands.

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1   # PowerShell activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Windows (cmd.exe):

```cmd
python -m venv venv
venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

macOS / Linux (bash/zsh):

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

## ▶️ Run the API (exact commands)

There are two equivalent ways to run the app in this repository: using the original `app` package or the `src.app` package. Use one of the commands below.

Recommended (uses `src.app`):

```powershell
# start on port 8001 to avoid collisions on some machines
python -m uvicorn src.app.main:app --reload --port 8001
```

Alternate (original package layout):

```powershell
python -m uvicorn app.main:app --reload --port 8000
```

If `uvicorn` is not on your PATH, the `python -m uvicorn` form above ensures the interpreter-installed entrypoint is used.

Open the automatic API docs after starting the server:

- Swagger UI: `http://127.0.0.1:8001/docs` (or port you used)
- Redoc: `http://127.0.0.1:8001/redoc`

---

## ✅ Run the automated test script
Start the server (see previous section). Then, in a separate shell (with the virtualenv activated), run:

```powershell
python tests/test_api.py
```

The script exercises the endpoints in this order: POST /expenses, GET /expenses, GET /expenses/category/{category}, GET /expenses/total, GET /expenses/total/{category}, DELETE /expenses/{id}, and final GET /expenses to confirm deletion.

---

## 🔎 Example usage (curl)

Add an expense:

```bash
curl -X POST "http://127.0.0.1:8001/expenses" -H "Content-Type: application/json" -d \
'{"id":1,"title":"Lunch","amount":250.5,"category":"Food","date":"2026-08-01"}'
```

List expenses:

```bash
curl http://127.0.0.1:8001/expenses
```

Get total:

```bash
curl http://127.0.0.1:8001/expenses/total
```

---

## ⚠️ Notes & Troubleshooting
- The app stores data in `expenses.json` in the project root. If that file is missing or corrupted the service will initialize/repair it as an empty list.
- If you see JSON serialization errors about `date`, a fix is included: `src/app/storage.py` and `app/storage.py` use `json.dump(..., default=str)` to persist date values as strings.
- If the server fails to bind to port 8000, either stop the other process or start on another port (e.g. `--port 8001`).

---

## 🧾 License
MIT

---

If you'd like, I can also:
- Add a GitHub Actions workflow to run `tests/test_api.py` on push
- Add a `Dockerfile` and `docker-compose.yml` for containerized runs
- Add a screenshot of Swagger UI and embed it in this README

Choose one and I'll implement it next.


