"""Custom exceptions used by the Library Management System."""


class LibraryError(Exception):
    """Base class for all library-related errors."""


class BookNotFoundError(LibraryError):
    """Raised when a book ID does not exist in the library."""


class MemberNotFoundError(LibraryError):
    """Raised when a member ID does not exist in the library."""


class BookUnavailableError(LibraryError):
    """Raised when trying to borrow a book that is already on loan."""


class BorrowLimitError(LibraryError):
    """Raised when a member has reached their borrowing limit."""
