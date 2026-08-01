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

These commands install the project from scratch. Start in the directory where you want to clone the repository.

1) Clone the repository:

```bash
git clone https://github.com/your-username/smart-expense-tracker-api.git
cd smart-expense-tracker-api
```

2) Create the virtual environment:

- Windows PowerShell:

```powershell
python -m venv venv
```

- Windows cmd.exe:

```cmd
python -m venv venv
```

- macOS / Linux (bash/zsh):

```bash
python3 -m venv venv
```

3) Activate the virtual environment:

- Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

- Windows cmd.exe:

```cmd
venv\Scripts\activate.bat
```

- macOS / Linux (bash/zsh):

```bash
source venv/bin/activate
```

4) Upgrade pip and install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

## ▶️ Run the API (exact commands)

Start the server after dependencies are installed and the virtual environment is activated.

Recommended command:

```bash
python -m uvicorn src.app.main:app --reload --port 8001
```

Alternate command using the original package layout:

```bash
python -m uvicorn app.main:app --reload --port 8000
```

If `uvicorn` is not on your PATH, using `python -m uvicorn` ensures the interpreter-installed entrypoint is used.

Open the automatic API docs after starting the server:

- Swagger UI: `http://127.0.0.1:8001/docs` (or the port you used)
- Redoc: `http://127.0.0.1:8001/redoc`

---

## ✅ Run the automated test script

Open a second shell with the virtual environment activated, then run:

```bash
python tests/test_api.py
```

This test script performs these steps:

1. Add an expense with POST `/expenses`
2. Retrieve all expenses with GET `/expenses`
3. Filter expenses by category with GET `/expenses/category/{category}`
4. Retrieve total expenses with GET `/expenses/total`
5. Retrieve total by category with GET `/expenses/total/{category}`
6. Delete the expense with DELETE `/expenses/{id}`
7. Confirm deletion with GET `/expenses`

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
- The app stores data in `expenses.json` in the project root. If that file is missing or corrupted the service will initialize or repair it as an empty list.
- If `uvicorn` fails to start on port 8000 or 8001, use a different free port with `--port <port>`.
- If you need to reset stored expense data, stop the server and replace `expenses.json` with `[]`.

---

 



