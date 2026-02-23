from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# CAMBIA usuario y contraseña
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:root123@localhost:5432/matricula_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# Dependencia para abrir/cerrar sesión
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()