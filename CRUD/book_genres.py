import sqlite3

def _link_book_genre(conn: sqlite3.Connection, book_id: int, genre_id: int):
    cursor = conn.cursor()
    cursor.execute(
            "INSERT OR IGNORE INTO book_genres (book_id, genre_id) VALUES (?, ?)",
            (book_id, genre_id)
            )
