"""
TODO
validation of data types since SQLite has type affinity only!

Q: When I delete a member, are all their loans (linked by member ID) and
hence their fines, also deleted too. Or do I need to do this manually to
prevent bugs?
"""
import sqlite3
from models import MemberData
from utils import get_fields
from dataclasses import asdict


def get_member(conn: sqlite3.Connection, member_id: int) -> MemberData:
    columns = ", ".join(MemberData.__dataclass_fields__.keys())
    cursor = conn.cursor()
    cursor.execute(
        f"SELECT {columns} from members WHERE member_id = ?", (member_id,)
        )
    return MemberData(*cursor.fetchone())


def add_member(conn: sqlite3.Connection, member: MemberData) -> None:
    """
    DOB has date type used here as when str type used,
    format open to interpretation
    """
    # Using a dict like this means I can allow the SQL schema default
    # values to apply in the case the Python function is called without
    # an argument being passed for the field. Otherwise, I would need to
    # have IF/ELSE conditions with similiar INSERT commands bar one field
    # depending on whether a non-default arg was passed or not.

    fields = get_fields(member)
    columns = ", ".join(fields.keys())
    placeholders = ", ".join(["?"] * len(fields))

    try:
        cursor = conn.cursor()
        cursor.execute(
            f"INSERT INTO members ({columns}) VALUES ({placeholders})",
            tuple(fields.values())
            )
        conn.commit()
    except Exception:
        conn.rollback()  # redundant for one INSERT but good practice
        raise


def update_member(conn: sqlite3.Connection, member_id: int, member: MemberData) -> None:
    """
    DOB and start date are static for member records
    """
    if all(v is None for v in asdict(member).values()):
            raise ValueError("At least one field needs updating "
                             "(name, email_address)")

    # TODO - how to make it so DOB and start date are immutable for a record?

    fields = get_fields(member)
    set_condition = ", ".join(f"{col} = ?" for col in fields.keys())
    try:
        cursor = conn.cursor()
        cursor.execute(
            f"UPDATE members SET {set_condition} WHERE member_id = ?",
            (*fields.values(), member_id,)
            )
        if cursor.rowcount == 0:
            print(f"No member found with ID {member_id}")
        conn.commit()
    except Exception:
        conn.rollback()
        raise


def delete_member(conn: sqlite3.Connection, member_id: int) -> None:
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM members WHERE member_id = ?",
                       (member_id,))
        if cursor.rowcount == 0:
            print(f"No member found with ID {member_id}")
        conn.commit()
    except Exception:
        conn.rollback()
        raise
