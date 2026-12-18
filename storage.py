"""File handling: loading and saving library data as CSV files."""

import csv
import os

from models import Book, Member


class FileManager:
    """Reads and writes books and members to CSV files."""

    BOOK_HEADER = ["book_id", "title", "author", "year", "available"]
    MEMBER_HEADER = ["member_id", "name", "borrowed_ids"]

    DEFAULT_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                  "data")

    def __init__(self, data_folder=DEFAULT_FOLDER):
        """Set up file paths inside the given data folder."""
        self.data_folder = data_folder
        self.books_file = os.path.join(data_folder, "books.csv")
        self.members_file = os.path.join(data_folder, "members.csv")

    def ensure_folder(self):
        """Create the data folder if it does not exist yet."""
        os.makedirs(self.data_folder, exist_ok=True)

    def load_books(self):
        """Read books from CSV and return them as a list of Book objects."""
        books = []
        try:
            with open(self.books_file, newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    books.append(Book(row["book_id"], row["title"],
                                      row["author"], row["year"],
                                      row["available"] == "True"))
        except FileNotFoundError:
            print(f"Note: {self.books_file} not found, starting empty.")
        except (KeyError, ValueError) as error:
            print(f"Warning: books file is damaged ({error}).")
        return books

    def load_members(self):
        """Read members from CSV and return them as a list of Members."""
        members = []
        try:
            with open(self.members_file, newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    ids = [i for i in row["borrowed_ids"].split(";") if i]
                    members.append(Member(row["member_id"], row["name"], ids))
        except FileNotFoundError:
            print(f"Note: {self.members_file} not found, starting empty.")
        except KeyError as error:
            print(f"Warning: members file is damaged ({error}).")
        return members

    def save_books(self, books):
        """Write the list of books to CSV."""
        self._write(self.books_file, self.BOOK_HEADER,
                    [book.to_row() for book in books])

    def save_members(self, members):
        """Write the list of members to CSV."""
        self._write(self.members_file, self.MEMBER_HEADER,
                    [member.to_row() for member in members])

    def _write(self, path, header, rows):
        """Write a header and rows to a CSV file."""
        self.ensure_folder()
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(rows)
