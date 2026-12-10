from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

DATABASE_URL = "mysql+pymysql://root:cfg@1234@localhost:3306/employee_leave_db"
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine

)
base = declarative_base()
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()       