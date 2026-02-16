"""Web app launcher: starts Flask and opens in browser.

Usage:
  python run_app.py
  python run_app.py --browser
"""
import os
import sys
import webbrowser
from threading import Timer

if getattr(sys, "frozen", False):
    os.chdir(os.path.dirname(sys.executable))
else:
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from app import db
from app.models import User, Currency

app = create_app()

PORT = 5001
URL = f"http://127.0.0.1:{PORT}"


def _seed_currencies():
    """Ensure KES and USD exist as active currencies."""
    defaults = [("KES", "Ksh"), ("USD", "$")]
    for code, symbol in defaults:
        if not Currency.query.filter_by(code=code).first():
            db.session.add(Currency(code=code, symbol=symbol, is_active=True))
    db.session.commit()


def _init_db():
    """Initialize database, migrate if needed, create admin user."""
    with app.app_context():
        db.create_all()
        _seed_currencies()
        uri = app.config.get("SQLALCHEMY_DATABASE_URI", "")
        if uri.startswith("sqlite:///"):
            db_path = uri.replace("sqlite:///", "").replace("\\", "/")
            if not os.path.isabs(db_path):
                db_path = os.path.join(os.getcwd(), "ledger.db")
            try:
                from app.migrate_db import migrate
                migrate(str(db_path))
            except Exception:
                pass
        if not User.query.filter_by(role="admin").first():
            admin = User(username="admin", email="admin@ledger.local")
            admin.set_password("admin123")
            admin.role = "admin"
            db.session.add(admin)
            db.session.commit()


def open_browser():
    webbrowser.open_new(URL)


if __name__ == "__main__":
    _init_db()
    Timer(1.5, open_browser).start()
    app.run(host="127.0.0.1", port=PORT, debug=False, use_reloader=False)
