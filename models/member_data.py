from dataclasses import dataclass
from datetime import date
import re

@dataclass
class MemberData:
    name: str
    email_address: str
    date_of_birth: date
    membership_start_date: date | None = None

    # Validation
    def __post_init__(self):
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        if not re.fullmatch(pattern, self.email_address):
            raise ValueError(f"Invalid email address: {self.email_address}")

