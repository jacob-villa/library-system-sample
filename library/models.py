from dataclasses import dataclass


@dataclass(frozen=True)
class Book:
    id: int
    title: str
    author: str
    borrower: str | None = None

    @property
    def available(self) -> bool:
        return self.borrower is None
