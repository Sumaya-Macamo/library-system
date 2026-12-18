# Library Management System

## Purpose
A small command-line program for a library. Staff can keep a catalogue of
books, register members, lend and return books, and search the catalogue.
All data is saved to CSV files so it is kept between runs.

## Requirements
- Python 3.8 or newer (no extra packages needed)

## Installation
```
git clone https://github.com/<Sumaya-Macamo>/library-management-system.git
cd library-management-system
```

## How to run
```
python main.py
```

If `python` is not recognised on Windows, use:
```
py main.py
```

## Example usage
```
===== Library Management System =====
 1. List all books
 2. List all members
 3. Add a book
 4. Add a member
 5. Borrow a book
 6. Return a book
 7. Search books
 0. Save and exit
Choose an option: 5
Member ID: M002
Book ID: B001
Book borrowed successfully.

Choose an option: 5
Member ID: M002
Book ID: B001
Error: 'Things Fall Apart' is already on loan.
```

## Key features
- List, add and search books
- Register members
- Borrow and return books (max 3 books per member)
- Clear error messages for invalid IDs, unavailable books and limits
- Data saved to and loaded from CSV files

## Files
| File | Contents |
|------|----------|
| `main.py` | `Menu` class: the interactive text menu (run this file) |
| `library.py` | `Library` class: core logic for books, members and loans |
| `models.py` | `Book` and `Member` classes |
| `storage.py` | `FileManager` class: reads and writes the CSV files |
| `exceptions.py` | Custom exception classes |
| `data/books.csv` | Sample book data |
| `data/members.csv` | Sample member data |
