import sqlite3


class DatabaseManager:

    def __init__(self):

        self.connection = sqlite3.connect("ai_gui.db")
        self.cursor = self.connection.cursor()

        self.create_tables()

    def create_tables(self):

        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS chats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                prompt TEXT,
                response TEXT
            )
            """
        )

        self.connection.commit()

    def save_chat(self, prompt, response):

        self.cursor.execute(
            """
            INSERT INTO chats (prompt, response)
            VALUES (?, ?)
            """,
            (prompt, response)
        )

        self.connection.commit()

    def get_chats(self):

        self.cursor.execute(
            "SELECT * FROM chats"
        )

        return self.cursor.fetchall()

    def export_chats(self):

        chats = self.get_chats()

        with open(
            "chat_export.txt",
            "w",
            encoding="utf-8"
        ) as file:

            for chat in chats:

                file.write(
                    f"USER:\n{chat[1]}\n\n"
                )

                file.write(
                    f"AI:\n{chat[2]}\n"
                )

                file.write(
                    "\n" + "=" * 60 + "\n\n"
                )

        return "chat_export.txt"