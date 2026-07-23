"""
Crucially, no delete option for a loan since its important
to preserve these records.
"""
import sqlite3
from utils import get_fields
from models import LoanData


def get_loan(conn: sqlite3.Connection, loan_id: int) -> LoanData:
    columns = ", ".join(LoanData.__dataclass_fields__.keys())
    cursor = conn.cursor()
    cursor.execute(
        f"SELECT {columns} from loans WHERE loan_id = ?", (loan_id,)
        )
    return LoanData(*cursor.fetchone())


def add_loan(conn: sqlite3.Connection, loan: LoanData) -> None:
    try:
        _create_loan_logic(conn, loan)
        conn.commit()
    except Exception as e:
        conn.rollback()  # redundant for one INSERT but good practice
        raise


def _create_loan_logic(conn: sqlite3.Connection, loan: LoanData) -> int:
    fields = get_fields(loan)
    columns = ", ".join(fields.keys())
    placeholders = ", ".join(["?"] * len(fields))

    cursor = conn.cursor()
    cursor.execute(
            f"INSERT INTO loans ({columns}) VALUES ({placeholders})",
            tuple(fields.values())
            )
    return cursor.lastrowid


# UPDATE
# DELETE?
