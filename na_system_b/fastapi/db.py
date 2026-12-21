import asyncpg

PROTOCOL = "postgresql"
USERNAME = "admin"
PASSWORD = "adminadmin"
HOST = "127.0.0.1"
PORT = 5432
DATABASE = "database"

POSTGRESQL_URL = f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"


# create table
async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        password VARCHAR(50) NOT NULL
    )
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def create_user(username, password):
    sql = f"""
    INSERT INTO users
    (username, password)
    VALUES
    ('{username}', '{password}')
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def read_user():
    sql = f"""
    SELECT * FROM users
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        result = await conn.fetch(sql)
        print(result)
        return result
    finally:
        await conn.close()


async def update_user(id, username, password):
    sql = f"""
    UPDATE users
    SET username = '{username}', password = '{password}'
    WHERE id = {id}
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


async def delete_user(id):
    sql = f"""
    DELETE FROM users WHERE id = {id}
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


if __name__ == "__main__":
    import asyncio
    # asyncio.run(asyncpg.connect(POSTGRESQL_URL));
    # asyncio.run(create_table())
    # asyncio.run(create_user("aaaaaa", "aaaaaa"));
    # asyncio.run(create_user("bbbbbb", "bbbbbb"));
    # asyncio.run(read_user())
    # asyncio.run(delete_user(1))
    asyncio.run(update_user(3, "zzzzzz", "zzzzzz"))
    print("success")