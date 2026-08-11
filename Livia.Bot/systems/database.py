import sqlite3


conn = sqlite3.connect(
    "botdata.db"
)

cursor = conn.cursor()


def setup():

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id TEXT PRIMARY KEY,
        name TEXT,
        messages INTEGER DEFAULT 0,
        mood TEXT DEFAULT 'normal'
    )
    """)

    conn.commit()



def add_user(user_id, name):

    cursor.execute(
        """
        INSERT OR IGNORE INTO users(id,name)
        VALUES(?,?)
        """,
        (str(user_id), name)
    )

    conn.commit()



def add_message(user_id):

    cursor.execute(
        """
        UPDATE users
        SET messages = messages + 1
        WHERE id=?
        """,
        (str(user_id),)
    )

    conn.commit()



def get_user(user_id):

    cursor.execute(
        """
        SELECT * FROM users WHERE id=?
        """,
        (str(user_id),)
    )

    return cursor.fetchone()