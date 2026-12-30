import sqlite3

def init_db():
    connection=sqlite3.connect("atlas.db")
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

