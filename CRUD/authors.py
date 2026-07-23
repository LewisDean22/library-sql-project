"""
TODO
validation of data types since SQLite has type affinity only!
"""
import sqlite3


def get_author(conn: sqlite3.Connection, author_id: int) -> str:
    cursor = conn.cursor()
    cursor.execute(
        f"SELECT name from authors WHERE author_id = ?", (author_id,)
        )
    return cursor.fetchone()[0]


def add_author(conn: sqlite3.Connection, name: str) -> None:
    try:
        _create_author_logic(conn, name)
        conn.commit()
    except Exception as e:
        conn.rollback()  # redundant for one INSERT but good practice
        raise

def _create_author_logic(conn: sqlite3.Connection, name: str) -> int:
    cursor = conn.cursor()
    cursor.execute("INSERT INTO authors (name) VALUES (?)", (name,))
    return cursor.lastrowid


def update_author(conn: sqlite3.Connection, author_id: int, name: str) -> None:
    try:
        _update_author_logic(conn, author_id, name)
        conn.commit()
    except Exception as e:
        conn.rollback()  # redundant for one INSERT but good practice
        raise


def _update_author_logic(conn: sqlite3.Connection, author_id: int, name: str) -> None:
    if name is None:
        raise ValueError("At least one field needs updating (name)")

    cursor = conn.cursor()
    cursor.execute(
            "UPDATE authors SET name = ? WHERE author_id = ?",
            (name, author_id)
            )
    if cursor.rowcount == 0:
            print(f"No author found with ID {author_id}")


def delete_author(conn: sqlite3.Connection, author_id: int) -> None:
    try:
        _delete_author_logic(conn, author_id)
        conn.commit()
    except Exception as e:
        conn.rollback()  # redundant for one INSERT but good practice
        raise


def _delete_author_logic(conn: sqlite3.Connection, author_id: int) -> None:
    cursor = conn.cursor()
    cursor.execute("DELETE FROM authors WHERE author_id = ?", (author_id,))
    if cursor.rowcount == 0:
        print(f"No author found with ID {author_id}")
