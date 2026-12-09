# Inventory Restocker AI Agent

A beginner-friendly inventory management agent built with Python, Flask and SQLite. It checks product stock, estimates demand from the supplied average daily sales, calculates reorder points and recommends order quantities.

## Features
- Inventory dashboard and sample products
- Add products and supplier information
- Demand-based reorder-point calculation
- Low-stock alerts and reorder quantity recommendations
- Simulated stock receiving that updates SQLite
- Unit tests for agent decisions

## Setup (Windows PowerShell)
Use Python 3.14 or 3.15 if that is what is installed on your computer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

If PowerShell blocks activation, run this in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Agent logic
- Reorder point = average daily sales × (supplier lead time + safety buffer days)
- Target stock = average daily sales × target stock-cover days
- Suggested reorder quantity = max(0, target stock − current stock)

The agent is a transparent rule-based decision agent, not a trained machine-learning model. Its demand forecast uses the daily-sales estimate entered for each product. For a real deployment, connect it to sales history, supplier APIs and purchase-order approval.

## Project structure
```text
Inventory_Restocker_AI_Agent/
├── app.py
├── agent.py
├── database.py
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
├── SCREENSHOT_CHECKLIST.md
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── data/
│   └── inventory.db  (created automatically)
└── tests/
    └── test_agent.py
```
