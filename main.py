"""Entry point: a text menu that lets the user operate the library.

Run with:  python main.py
"""

from exceptions import LibraryError
from library import Library


class Menu:
    """Displays the menu and handles user choices."""

    OPTIONS = {
        "1": "List all books",
        "2": "List all members",
        "3": "Add a book",
        "4": "Add a member",
        "5": "Borrow a book",
        "6": "Return a book",
        "7": "Search books",
        "0": "Save and exit",
    }

    def __init__(self, library):
        """Store the library this menu controls."""
        self.library = library
        self.running = True

    def show(self):
        """Print the menu options."""
        print("\n===== Library Management System =====")
        for key, label in self.OPTIONS.items():
            print(f" {key}. {label}")

    def ask_year(self):
        """Ask for a publication year until a valid number is entered."""
        while True:
            try:
                year = int(input("Year: "))
                if 0 < year <= 2100:
                    return year
                print("Please enter a realistic year.")
            except ValueError:
                print("Year must be a whole number.")

    def print_list(self, items):
        """Print each item on its own line, or a message if empty."""
        if not items:
            print("Nothing to show.")
        for item in items:
            print(" ", item)

    def handle(self, choice):
        """Carry out the action that matches the user's choice."""
        lib = self.library
        if choice == "1":
            self.print_list(list(lib.books.values()))
        elif choice == "2":
            self.print_list(list(lib.members.values()))
        elif choice == "3":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            book = lib.add_book(title, author, self.ask_year())
            print("Added:", book)
        elif choice == "4":
            member = lib.add_member(input("Name: ").strip())
            print("Registered:", member)
        elif choice == "5":
            member_id = input("Member ID: ").strip().upper()
            book_id = input("Book ID: ").strip().upper()
            lib.borrow_book(member_id, book_id)
            print("Book borrowed successfully.")
        elif choice == "6":
            member_id = input("Member ID: ").strip().upper()
            book_id = input("Book ID: ").strip().upper()
            lib.return_book(member_id, book_id)
            print("Book returned successfully.")
        elif choice == "7":
            self.print_list(lib.search_books(input("Keyword: ").strip()))
        elif choice == "0":
            lib.save()
            print("Data saved. Goodbye!")
            self.running = False
        else:
            print("Invalid option, please try again.")

    def run(self):
        """Keep showing the menu until the user chooses to exit."""
        while self.running:
            self.show()
            choice = input("Choose an option: ").strip()
            try:
                self.handle(choice)
            except LibraryError as error:
                print("Error:", error)


if __name__ == "__main__":
    Menu(Library()).run()
