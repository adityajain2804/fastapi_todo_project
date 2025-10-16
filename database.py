# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database ka URL (file create hogi: todos.db)
SQLALCHEMY_DATABASE_URL = "sqlite:///./todos.db"

# Engine create karte hain (check_same_thread=False SQLite ke liye zaroori hota hai)
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal har request ke liye ek session create karega
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class jisse sab models inherit karenge
Base = declarative_base()

# Dependency function (FastAPI ke liye)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
