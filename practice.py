from sqlalchemy import text
from db import engine
import pandas as pd
import psycopg

def query_text(filename:str):
    path = 'query/'+filename
    with open(path, "r", encoding="utf-8") as file:
        sql_script = file.read()
    return text(sql_script)


with engine.connect() as conn:
    result = conn.execute(query_text('practice.sql'))
    for row in result:
        print(row.id, row.market, row.location)

query = text("""
    SELECT starts_at, price FROM prices
    WHERE series_id = :series_id
    ORDER BY starts_at DESC
    LIMIT 5
""")

with engine.connect() as conn:
    for row in conn.execute(query_text('practice2.sql'), {"series_id": 1}):
        print(row.starts_at, row.series_id, row.price)

with engine.connect() as conn:
    df = pd.read_sql(query_text('practice4.sql'), conn)

print(df.head())

