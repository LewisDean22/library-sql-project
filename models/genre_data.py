from dataclasses import dataclass

@dataclass
class GenreData:
    name: str
    age_rating: int | None = None
    parent_genre_id: int | None = None
