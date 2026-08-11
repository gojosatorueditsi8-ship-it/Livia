from systems.database import cursor, conn



def ranking():

    cursor.execute("""
    SELECT name,messages 
    FROM users
    ORDER BY messages DESC
    LIMIT 5
    """)


    return cursor.fetchall()