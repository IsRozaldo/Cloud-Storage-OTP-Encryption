import sqlite3


def create_connection():
    conn = sqlite3.connect("secure_cloud.db")
    return conn


def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
       CREATE TABLE IF NOT EXISTS users(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          username TEXT UNIQUE,
          password_hash TEXT,
          mfa_secret TEXT
       )
       """)

    cursor.execute("""
       CREATE TABLE IF NOT EXISTS files (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           user_id INTEGER,
           file_name TEXT,
           encrypted_path TEXT,
           upload_date TEXT
       )
       """)

    conn.commit()
    conn.close()