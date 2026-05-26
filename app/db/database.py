from collections.abc import Generator

from sqlmodel import SQLModel, Session, create_engine

DATABASE_URL = "sqlite:///./fastbox.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})


def SessionLocal() -> Session:
    return Session(engine)


def init_db() -> None:
    from app.db.models import agent, delivery_run, package, report, warehouse  # noqa: F401

    SQLModel.metadata.create_all(bind=engine)


def get_db_session() -> Generator[Session, None, None]:
    with Session(engine) as db:
        yield db
