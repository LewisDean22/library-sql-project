import sqlite3
from utils import get_fields
from models import BookData, GenreData
from CRUD.genres import _create_genre_logic
from CRUD.authors import _create_author_logic
from CRUD.book_authors import _link_book_author
from CRUD.book_genres import _link_book_genre


def get_book(conn: sqlite3.Connection, book_id: int) -> BookData:
    columns = ", ".join(BookData.__dataclass_fields__.keys())
    cursor = conn.cursor()
    cursor.execute(
        f"SELECT {columns} from books WHERE book_id = ?", (book_id,)
        )
    return BookData(*cursor.fetchone())


def add_book(
        conn: sqlite3.Connection,
        book: BookData,
        authors: str | list[str] | None = None,
        author_ids: int | list[int] | None = None,
        genres: GenreData | list[GenreData] | None = None,
        genre_ids: int | list[int] | None = None,
    ) -> None:
    """
    bool is an int subclass in Python so True/False
    will cast to 1/0 due to integer type affinity
    of the is_high_demand field.
    """
    if authors is None and author_ids is None:
        raise ValueError("At least one author must be provided, "
                            "whether as an author string or an "
                            "existing author's ID.")
    if genres is None and genre_ids is None:
        raise ValueError("At least one genre must be provided, "
                        "whether as a GenreData object or an "
                        "existing genre's ID.")

    try:
        book_id = _create_book_logic(conn, book)

        # Needed such that the for loop below works in general
        if isinstance(author_ids, int):
            author_ids = [author_ids]
        if isinstance(genre_ids, int):
            genre_ids = [genre_ids]
        if isinstance(authors, str):
            authors = [authors]
        if isinstance(genres, GenreData):
            genres = [genres]

        for author in (authors or []):
            author_id = _create_author_logic(conn, author)
            _link_book_author(conn, book_id, author_id)
        for author_id in (author_ids or []):
            _link_book_author(conn, book_id, author_id)

        for genre in (genres or []):
            genre_id = _create_genre_logic(conn, genre)
            _link_book_genre(conn, book_id, genre_id)
        for genre_id in (genre_ids or []):
            _link_book_genre(conn, book_id, genre_id)

        conn.commit()

    except sqlite3.IntegrityError as e:
        # Needed if SQL Check condition fails, e.g.
        conn.rollback()
        raise ValueError(f"Invalid book data - {e}") from e
    except Exception as e:
        conn.rollback()
        raise


def _create_book_logic(
        conn: sqlite3.Connection,
        book: BookData
    ) -> int:

    fields = get_fields(book)
    columns = ", ".join(fields.keys())
    placeholders = ", ".join(["?"] * len(fields))

    cursor = conn.cursor()
    cursor.execute(
            f"INSERT INTO books ({columns}) VALUES ({placeholders})",
            tuple(fields.values())
            )
    return cursor.lastrowid

################################## TODO

# UPDATE BOOK
# DELETE BOOK - should be restricted if loan exists (historical record needed)
