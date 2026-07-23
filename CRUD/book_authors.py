import sqlite3

def _link_book_author(conn: sqlite3.Connection, book_id: int, author_id: int):
    cursor = conn.cursor()
    cursor.execute(
            "INSERT OR IGNORE INTO book_authors (book_id, author_id) VALUES (?, ?)",
            (book_id, author_id)
            )



