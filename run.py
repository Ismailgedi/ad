"""Run the financial ledger application."""
import os

# Set up the app context before importing (needed for app package)
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from app import db
from app.models import User, Currency, LedgerEntry, AuditLog

app = create_app()


def _seed_currencies():
    """Ensure KES and USD exist as active currencies."""
    defaults = [("KES", "Ksh"), ("USD", "$")]
    for code, symbol in defaults:
        if not Currency.query.filter_by(code=code).first():
            db.session.add(Currency(code=code, symbol=symbol, is_active=True))
    db.session.commit()


@app.cli.command("init-db")
def init_db():
    """Create database tables and an admin user if none exists."""
    with app.app_context():
        db.create_all()
        _seed_currencies()
        admin = User.query.filter_by(role="admin").first()
        if not admin:
            admin = User(username="admin", email="admin@ledger.local")
            admin.set_password("admin123")
            admin.role = "admin"
            db.session.add(admin)
            db.session.commit()
            print("Created admin user: username=admin, password=admin123")
        else:
            print("Admin user already exists.")
        print("Database initialized.")


@app.cli.command("clear-db")
def clear_db():
    """Clear all data: ledger entries, audit logs, users. Re-seeds currencies and admin."""
    with app.app_context():
        db.create_all()
        deleted_entries = LedgerEntry.query.delete()
        deleted_audits = AuditLog.query.delete()
        deleted_users = User.query.delete()
        db.session.commit()
        _seed_currencies()
        admin = User(username="admin", email="admin@ledger.local")
        admin.set_password("admin123")
        admin.role = "admin"
        db.session.add(admin)
        db.session.commit()
        print(f"Cleared: {deleted_entries} entries, {deleted_audits} audit logs, {deleted_users} users.")
        print("Re-seeded currencies and admin. Login: admin / admin123")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        _seed_currencies()
        # Migrate existing DBs (adds timezone, updated_at, audit_logs)
        uri = app.config.get("SQLALCHEMY_DATABASE_URI", "")
        if uri.startswith("sqlite:///"):
            db_path = uri.replace("sqlite:///", "")
            if not os.path.isabs(db_path):
                db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), db_path)
            try:
                from app.migrate_db import migrate
                migrate(str(db_path))
            except Exception as e:
                print(f"Migration note: {e}")
        if not User.query.filter_by(role="admin").first():
            admin = User(username="admin", email="admin@ledger.local")
            admin.set_password("admin123")
            admin.role = "admin"
            db.session.add(admin)
            db.session.commit()
            print("Created admin user: username=admin, password=admin123")
    app.run(debug=True, port=5000)
