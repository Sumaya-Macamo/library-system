"""The Library class: the core logic that ties books and members together."""

from exceptions import (BookNotFoundError, BookUnavailableError,
                        BorrowLimitError, LibraryError, MemberNotFoundError)
from models import Book, Member
from storage import FileManager


class Library:
    """Manages the collection of books, the members and the loans."""

    def __init__(self, file_manager=None):
        """Load books and members using the given FileManager."""
        self.file_manager = file_manager or FileManager()
        self.books = {b.book_id: b for b in self.file_manager.load_books()}
        self.members = {m.member_id: m
                        for m in self.file_manager.load_members()}

    def add_book(self, title, author, year):
        """Add a new book with an automatically generated ID."""
        if not title or not author:
            raise LibraryError("Title and author cannot be empty.")
        book_id = f"B{len(self.books) + 1:03d}"
        while book_id in self.books:
            book_id = f"B{int(book_id[1:]) + 1:03d}"
        book = Book(book_id, title, author, year)
        self.books[book_id] = book
        return book

    def add_member(self, name):
        """Register a new member with an automatically generated ID."""
        if not name:
            raise LibraryError("Name cannot be empty.")
        member_id = f"M{len(self.members) + 1:03d}"
        while member_id in self.members:
            member_id = f"M{int(member_id[1:]) + 1:03d}"
        member = Member(member_id, name)
        self.members[member_id] = member
        return member

    def find_book(self, book_id):
        """Return the book with this ID or raise BookNotFoundError."""
        if book_id not in self.books:
            raise BookNotFoundError(f"No book with ID '{book_id}'.")
        return self.books[book_id]

    def find_member(self, member_id):
        """Return the member with this ID or raise MemberNotFoundError."""
        if member_id not in self.members:
            raise MemberNotFoundError(f"No member with ID '{member_id}'.")
        return self.members[member_id]

    def borrow_book(self, member_id, book_id):
        """Lend a book to a member, checking availability and limits."""
        member = self.find_member(member_id)
        book = self.find_book(book_id)
        if not book.available:
            raise BookUnavailableError(f"'{book.title}' is already on loan.")
        if not member.can_borrow():
            raise BorrowLimitError(
                f"{member.name} already has {Member.MAX_BOOKS} books.")
        book.mark_borrowed()
        member.add_book(book_id)

    def return_book(self, member_id, book_id):
        """Take a book back from a member."""
        member = self.find_member(member_id)
        book = self.find_book(book_id)
        if not member.has_book(book_id):
            raise LibraryError(f"{member.name} does not have '{book.title}'.")
        member.remove_book(book_id)
        book.mark_returned()

    def search_books(self, keyword):
        """Return all books whose title or author contains the keyword."""
        return [book for book in self.books.values() if book.matches(keyword)]

    def save(self):
        """Save all books and members to file."""
        self.file_manager.save_books(self.books.values())
        self.file_manager.save_members(self.members.values())
