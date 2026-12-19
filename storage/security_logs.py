from datetime import datetime
from storage.database import create_connection


def add_security_log(username, action):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO security_logs (username, action, timestamp) VALUES (?, ?, ?)",
        (username, action, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )

    conn.commit()
    conn.close()


def get_security_logs(username):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT action, timestamp
        FROM security_logs
        WHERE username = ?
        ORDER BY id DESC
        """,
        (username,)
    )

    logs = cursor.fetchall()
    conn.close()

    return logs
