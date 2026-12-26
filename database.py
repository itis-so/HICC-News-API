import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "news.db"

def get_db_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def create_tables():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT NOT NULL,
            createdAt TEXT NOT NULL,
            updatedAt TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def get_all_articles():
    connection = get_db_connection()

    articles = connection.execute(
        "SELECT * FROM articles ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return [dict(article) for article in articles]


def get_article_by_id(article_id):
    connection = get_db_connection()

    article = connection.execute(
        "SELECT * FROM articles WHERE id = ?",
        (article_id,)
    ).fetchone()

    connection.close()

    if article is None:
        return None

    return dict(article)


def create_article(title, content, author, category):
    connection = get_db_connection()

    cursor = connection.execute(
        """
        INSERT INTO articles (title, content, author, category, createdAt, updatedAt)
        VALUES (?, ?, ?, ?, strftime('%Y-%m-%dT%H:%M:%S+09:00', 'now', 'localtime'), strftime('%Y-%m-%dT%H:%M:%S+09:00', 'now', 'localtime'))
        """,
        (title, content, author, category)
    )

    connection.commit()

    article_id = cursor.lastrowid

    connection.close()

    return article_id


def update_article(article_id, title, content, author, category):
    connection = get_db_connection()

    connection.execute(
        """
        UPDATE articles
        SET title = ?,
            content = ?,
            author = ?,
            category = ?,
            updatedAt = strftime('%Y-%m-%dT%H:%M:%S+09:00', 'now', 'localtime')
        WHERE id = ?
        """,
        (title, content, author, category, article_id)
    )

    connection.commit()
    connection.close()


def delete_article(article_id):
    connection = get_db_connection()

    connection.execute(
        "DELETE FROM articles WHERE id = ?",
        (article_id,)
    )

    connection.commit()
    connection.close()