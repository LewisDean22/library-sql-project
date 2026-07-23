from dataclasses import dataclass
from datetime import date

@dataclass
class LoanData:
    book_id: int
    member_id: int
    loan_date: date
    return_by: date
    returned_at: date | None = None
