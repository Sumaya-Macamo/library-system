"""Data model classes: Book and Member."""


class Book:
    """A single book held by the library."""

    def __init__(self, book_id, title, author, year, available=True):
        """Create a book with an ID, title, author, year and availability."""
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = int(year)
        self.available = available

    def mark_borrowed(self):
        """Mark the book as on loan."""
        self.available = False

    def mark_returned(self):
        """Mark the book as back on the shelf."""
        self.available = True

    def matches(self, keyword):
        """Return True if the keyword appears in the title or author."""
        keyword = keyword.lower()
        return keyword in self.title.lower() or keyword in self.author.lower()

    def to_row(self):
        """Convert the book to a list of strings for writing to CSV."""
        return [self.book_id, self.title, self.author,
                str(self.year), str(self.available)]

    def __str__(self):
        """Return a readable one-line description of the book."""
        status = "Available" if self.available else "On loan"
        return (f"[{self.book_id}] {self.title} by {self.author} "
                f"({self.year}) - {status}")


class Member:
    """A library member who can borrow books."""

    MAX_BOOKS = 3

    def __init__(self, member_id, name, borrowed_ids=None):
        """Create a member with an ID, name and list of borrowed book IDs."""
        self.member_id = member_id
        self.name = name
        self.borrowed_ids = borrowed_ids if borrowed_ids else []

    def can_borrow(self):
        """Return True if the member is below the borrowing limit."""
        return len(self.borrowed_ids) < self.MAX_BOOKS

    def add_book(self, book_id):
        """Record that the member has borrowed a book."""
        self.borrowed_ids.append(book_id)

    def remove_book(self, book_id):
        """Record that the member has returned a book."""
        self.borrowed_ids.remove(book_id)

    def has_book(self, book_id):
        """Return True if the member currently holds this book."""
        return book_id in self.borrowed_ids

    def to_row(self):
        """Convert the member to a list of strings for writing to CSV."""
        return [self.member_id, self.name, ";".join(self.borrowed_ids)]

    def __str__(self):
        """Return a readable one-line description of the member."""
        count = len(self.borrowed_ids)
        return f"[{self.member_id}] {self.name} - {count} book(s) borrowed"
