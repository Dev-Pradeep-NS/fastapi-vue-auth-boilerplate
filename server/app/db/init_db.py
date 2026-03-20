from app.db.session import Base, engine
import app.db.models  # noqa: F401


def init_tables() -> None:
    Base.metadata.create_all(bind=engine)
