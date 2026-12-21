
import asyncpg
import os

PROTOCOL = "postgresql"
USERNAME = "admin"
PASSWORD = "adminadmin"
HOST = os.getenv("DB_HOST", "localhost")
PORT = 5432
DATABASE = "database"

POSTGRESQL_URL = (
    f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
)


async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS api_users (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        age INTEGER NOT NULL
    )
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def create_user(name, age):
    sql = """
    INSERT INTO api_users (name, age)
    VALUES ($1, $2)
    RETURNING id, name, age
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        return await conn.fetchrow(sql, name, age)
    finally:
        await conn.close()


async def read_user():
    sql = "SELECT * FROM api_users ORDER BY id"
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        return await conn.fetch(sql)
    finally:
        await conn.close()
