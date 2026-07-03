import sqlite3
import os

DATABASE_PATH = "database/factorymind.db"


def create_database():

    if not os.path.exists("database"):
        os.makedirs("database")

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    # Documents table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            filetype TEXT,
            upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    # AI Chat table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ai_chat(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT,
            chat_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)

    conn.commit()
    conn.close()


def save_document(filename, filetype):

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO documents(filename, filetype)
        VALUES(?, ?)
    """, (filename, filetype))

    conn.commit()
    conn.close()


def get_all_documents():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM documents
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data

def delete_document(document_id):

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM documents WHERE id=?",
        (document_id,)
    )

    conn.commit()

    conn.close()

def save_chat(question, answer):

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO ai_chat(question, answer)

        VALUES(?,?)

    """, (question, answer))

    conn.commit()

    conn.close()


def get_chat_history():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""

        SELECT question, answer, chat_time

        FROM ai_chat

        ORDER BY id DESC

    """)

    history = cursor.fetchall()

    conn.close()

    return history