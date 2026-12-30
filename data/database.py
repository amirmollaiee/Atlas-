import sqlite3
DB_NAME="atlas.db"

def get_connection():
    connection=sqlite3.connect(DB_NAME)
    return connection

def init_db():
    connection=get_connection()
    connection.execute(
        """
CREATE TABLE IF NOT EXISTS tools(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       name TEXT NOT NULL,
       brand_model TEXT NOT NULL,
       quantity INTEGER NOT NULL,
       status TEXT NOT NULL,
       category TEXT NOT NULL,
       description TEXT

);
"""
    )
    connection.commit()
    connection.close()

