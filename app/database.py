import sqlite3

DATABASE_NAME = "av_incidents.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            incident_id TEXT UNIQUE NOT NULL,
            room_name TEXT NOT NULL,
            device_name TEXT NOT NULL,
            alert_type TEXT NOT NULL,
            last_seen TEXT NOT NULL,
            source TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()