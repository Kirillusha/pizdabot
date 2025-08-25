import sqlite3
from models import UserBot

class Database:
    def __init__(self, db_file: str):
        self.connection = sqlite3.connect(db_file)
        self.create_table()

    def create_table(self):
        with self.connection:
            self.connection.execute('''
            CREATE TABLE IF NOT EXISTS userbots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                api_id INTEGER NOT NULL,
                api_hash TEXT NOT NULL,
                session_name TEXT NOT NULL
            )
            ''')

    def add_userbot(self, userbot: UserBot):
        with self.connection:
            self.connection.execute('''
            INSERT INTO userbots (name, api_id, api_hash, session_name) 
            VALUES (?, ?, ?, ?)
            ''', (userbot.name, userbot.api_id, userbot.api_hash, userbot.session_name))

    def get_userbots(self):
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM userbots')
        return cursor.fetchall()

    def delete_userbot(self, userbot_id: int):
        with self.connection:
            self.connection.execute('DELETE FROM userbots WHERE id = ?', (userbot_id,))