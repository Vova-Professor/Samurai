import aiosqlite

async def init_db():
    sql_que = """
    CREATE TABLE IF NOT EXISTS users (
        username TEXT,
        user_id INTEGER,
        chat_id INTEGER,
        ban_links INTEGER,
        is_banned BOOLEAN,
        PRIMARY KEY (user_id, chat_id)
    )
    """

    async with aiosqlite.connect("users.db") as db:
        await db.execute(sql_que)
        await db.commit()


async def safe_user(username: str, user_id: int, chat_id: int, ban_links: int, is_banned: bool):
    sql_que = """
        INSERT INTO users (username, user_id, chat_id, ban_links, is_banned) VALUES (?, ?, ?, ?, ?)
        On CONFLICT(user_id, chat_id) DO UPDATE SET
            username = excluded.username,
            ban_links = excluded.ban_links,
            is_banned = excluded.is_banned
    """

    async with aiosqlite.connect("users.db") as db:
        await db.execute(sql_que, (username, user_id, chat_id, ban_links, is_banned))
        await db.commit()

    

async def get_id_by_username(username: str):
    sql_que = "SELECT user_id FROM users WHERE username = ?"
    async with aiosqlite.connect("users.db") as db:
        async with db.execute(sql_que, (username,)) as cursor:
            row = await cursor.fetchone()
            return row[0] if row else None

async def get_user_warnings(user_id: int, chat_id: int):
    sql_que = "SELECT ban_links FROM users WHERE user_id = ? AND chat_id = ?"
    async with aiosqlite.connect("users.db") as db:
        async with db.execute(sql_que, (user_id, chat_id)) as cursor:
            row = await cursor.fetchone()
            return row[0] if row and row[0] is not None else 0
