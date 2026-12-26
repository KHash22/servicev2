from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from config import settings

engine = create_engine(
    settings.database_url,
    echo = settings.db_echo,
    pool_pre_ping = True,
    pool_size = 5,
    max_overflow = 10,
)

SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

def get_session():
    with SessionLocal() as session:
        yield session

def query_text(filename:str):
    path = 'query/'+filename
    with open(path, "r", encoding="utf-8") as file:
        sql_script = file.read()
    return text(sql_script)
