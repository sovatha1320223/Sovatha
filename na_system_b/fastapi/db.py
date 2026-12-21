
import asyncpg
import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://admin:adminadmin@localhost:5432/database"
)


async def get_connection():
    return await asyncpg.connect(DATABASE_URL)


async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS api_users (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        age INTEGER NOT NULL
    );
    """

    conn = await get_connection()
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def create_user(name, age):
    sql = """
    INSERT INTO api_users (name, age)
    VALUES ($1, $2)
    RETURNING id, name, age;
    """

    conn = await get_connection()
    try:
        return await conn.fetchrow(sql, name, age)
    finally:
        await conn.close()


async def read_users():
    sql = """
    SELECT id, name, age
    FROM api_users
    ORDER BY id;
    """

    conn = await get_connection()
    try:
        return await conn.fetch(sql)
    finally:
        await conn.close()


async def read_user(user_id):
    sql = """
    SELECT id, name, age
    FROM api_users
    WHERE id = $1;
    """

    conn = await get_connection()
    try:
        return await conn.fetchrow(sql, user_id)
    finally:
        await conn.close()


async def update_user(user_id, name, age):
    sql = """
    UPDATE api_users
    SET name = $1, age = $2
    WHERE id = $3
    RETURNING id, name, age;
    """

    conn = await get_connection()
    try:
        return await conn.fetchrow(sql, name, age, user_id)
    finally:
        await conn.close()


async def delete_user(user_id):
    sql = """
    DELETE FROM api_users
    WHERE id = $1
    RETURNING id;
    """

    conn = await get_connection()
    try:
        return await conn.fetchrow(sql, user_id)
    finally:
        await conn.close()
