from app.db.init_db import init_tables
from app.db.session import SessionLocal
from app.services import crud


def init_db() -> None:
    init_tables()

    db = SessionLocal()
    try:
        if not crud.get_role_by_name(db, "user"):
            crud.create_role(db, "user", "Regular user")
        if not crud.get_role_by_name(db, "admin"):
            crud.create_role(db, "admin", "Administrator")
        if not crud.get_role_by_name(db, "moderator"):
            crud.create_role(db, "moderator", "Moderator")
    finally:
        db.close()

    print("Database initialized successfully!")


if __name__ == "__main__":
    init_db()
