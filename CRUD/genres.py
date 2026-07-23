"""
TODO
validation of data types since SQLite has type affinity only!
"""
import sqlite3
from dataclasses import asdict
from models import GenreData
from utils import get_fields


def get_genre(conn: sqlite3.Connection, genre_id: int) -> GenreData:
    columns = ", ".join(GenreData.__dataclass_fields__.keys())
    cursor = conn.cursor()
    cursor.execute(
        f"SELECT {columns} from genres WHERE genre_id = ?", (genre_id,)
        )
    return GenreData(*cursor.fetchone())


def add_genre(conn: sqlite3.Connection, genre: GenreData) -> None:
    try:
        _create_genre_logic(conn, genre)
        conn.commit()
    except Exception as e:
        conn.rollback()  # redundant for one INSERT but good practice
        raise


def _create_genre_logic(conn: sqlite3.Connection, genre: GenreData) -> int:
    fields = get_fields(genre)
    columns = ", ".join(fields.keys())
    placeholders = ", ".join(["?"] * len(fields))

    cursor = conn.cursor()
    cursor.execute(
            f"INSERT INTO genres ({columns}) VALUES ({placeholders})",
            tuple(fields.values())
            )
    return cursor.lastrowid


def update_genre(conn: sqlite3.Connection, genre_id: int, genre: GenreData) -> None:
    try:
        _update_genre_logic(conn, genre_id, genre)
        conn.commit()
    except Exception as e:
        conn.rollback()  # redundant for one INSERT but good practice
        raise


def _update_genre_logic(conn: sqlite3.Connection, genre_id: int,
                        genre: GenreData) -> None:

    if all(v is None for v in asdict(genre).values()):
        raise ValueError("At least one field needs updating "
                         "(name, age_rating, parent_genre_id)")

    fields = get_fields(genre)
    set_condition = ", ".join(f"{col} = ?" for col in fields.keys())

    cursor = conn.cursor()
    cursor.execute(
            f"UPDATE genres SET {set_condition} WHERE genre_id = ?",
            (*fields.values(), genre_id)
            )
    if cursor.rowcount == 0:
            print(f"No genres found with ID {genre_id}")


def delete_genre(conn: sqlite3.Connection, genre_id: int) -> None:
    try:
        _delete_genre_logic(conn, genre_id)
        conn.commit()
    except Exception as e:
        conn.rollback()  # redundant for one INSERT but good practice
        raise


def _delete_genre_logic(conn: sqlite3.Connection, genre_id: int) -> None:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM genres WHERE genre_id = ?", (genre_id,))
        if cursor.rowcount == 0:
            print(f"No genre found with ID {genre_id}")
