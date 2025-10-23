from .base import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from core.config import settings

DB_URL = f"{settings.db_type}+{settings.db_driver}://{settings.db_user}:{settings.db_user_password}@{settings.db_ip_address}:{settings.db_port}/{settings.db_name}"
engine = create_engine(url=DB_URL, echo=True)
local_session = sessionmaker(bind=engine, autoflush=False)
Base.metadata.create_all(engine)


def get_db():
    db = local_session()
    try:
        yield db
    finally:
        db.close()
