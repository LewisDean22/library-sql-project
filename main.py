"""
TODO: Loans/fines CRUD will require interesting SQL
"""
import sqlite3
import os
from datetime import date
from CRUD import *
from models import *
# from CRUD.query_practice import *


def establish_db_connection(db_filename: str,
                            rebuild: bool = False
                            ) -> sqlite3.Connection:
    db_exists = os.path.exists(db_filename)

    conn = sqlite3.connect(db_filename)  # will auto-create if does not exist
    conn.execute("PRAGMA foreign_keys = ON")  # PRAGMA does not persist in .db!
    # creates DB file if it did not exist prior to sqlite3.connect()
    if not db_exists or rebuild:
        with open("db/schema.sql") as f:
            conn.executescript(f.read())
        with open("db/seed.sql") as f:
            conn.executescript(f.read())
    return conn


def main() -> None:
    conn = establish_db_connection("db/library.db", rebuild=True)
    try:
        add_member(conn, MemberData("Daisy", "daisy@yahoo.com", date(2015, 12, 15)))

        print(get_book(conn, 1))

        add_book(
            conn,
            BookData("Harry Potter and the Philosopher Stone", "English",
                     100, False),
            authors = "JK Rowling",
            genres = GenreData("Fantasy", parent_genre_id=1) # FICTION PARENT GENRE
        )

    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
