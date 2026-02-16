# Financial Ledger — Web App

A web-based financial ledger application with role-based access control. Runs locally.

## Features

- **Single-entry transactions**: Record income (credit) or expense (debit)
- **Multi-currency**: KES and USD
- **Payment methods**: Cash, M-Pesa, Bank, Other
- **Africa/Nairobi timezone**: All timestamps in EAT (UTC+3)
- **Admin**: User management, audit, transfers, PDF exports
- **Users**: Own ledger, add entries, download PDF

## Quick Start

```bash
pip install -r requirements.txt
python run_app.py
```

Or double-click **Start Ledger.bat** (Windows).

Login: **admin** / **admin123**

## Development

- **Web (browser)**: `python run_app.py` — opens http://127.0.0.1:5001
- **Web (Flask only)**: `python run.py` — then open http://localhost:5000
- **CLI**: `flask init-db` to init, `flask clear-db` to reset

## Project Structure

```
├── app/
│   ├── models.py        # User, LedgerEntry, AuditLog, Currency
│   ├── routes/          # auth, ledger, admin, settings
│   └── templates/
├── run_app.py           # Launcher (browser mode)
├── run.py               # Flask server
└── requirements.txt
```

## Default Admin Account

- **Username**: admin
- **Password**: admin123
