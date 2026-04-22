"""Database connection setup for the desktop app.

Şu an SQLite kullanılıyor (yerel tek dosya, kurulum gerektirmez).
İleride PostgreSQL'e geçmek için aşağıdaki PostgreSQL bloğunu aktif edip
SQLite bloğunu yoruma almak yeterlidir.
"""
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# --- SQLite (aktif) --------------------------------------------------------
# Veritabanı dosyası: <repo>/desktop_app/autodamage.db
_DB_PATH = Path(__file__).resolve().parent.parent / "autodamage.db"
DATABASE_URL = f"sqlite:///{_DB_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    future=True,
    echo=False,
    connect_args={"check_same_thread": False},
)

# --- PostgreSQL (devre dışı) ----------------------------------------------
# from sqlalchemy import URL
# DB_CONFIG = {
#     "drivername": "postgresql+psycopg2",
#     "username": "autodamage_user",
#     "password": "Kartepe123??",
#     "host": "localhost",
#     "port": 5432,
#     "database": "autodamage",
# }
# DATABASE_URL = URL.create(**DB_CONFIG)
# engine = create_engine(DATABASE_URL, pool_pre_ping=True, future=True, echo=False)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)

Base = declarative_base()
