from dataclasses import dataclass

@dataclass
class BookData:
    title: str
    language: str
    page_count: int
    is_high_demand: bool
    isbn: str | None = None
    stock_count: int | None = None
    synopsis: str | None = None
    publisher: str | None = None
