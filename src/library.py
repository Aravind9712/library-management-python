# ----------------------------
# library.py
# ----------------------------
# This class manages all library operations like:
# adding books, borrowers, borrowing, returning, and searching.

from datetime import datetime, timedelta

class Library:
    def __init__(self):
        self.books = []
        self.borrowers = []

    # --- Book Management ---
    def add_book(self, book):
        self.books.append(book)
        print(f"✅ Book '{book.title}' added successfully.")

    def remove_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                self.books.remove(book)
                print(f"🗑️ Book '{book.title}' removed.")
                return
        print("❌ Book not found.")

    def search_books(self, keyword):
        results = [book for book in self.books if keyword.lower() in book.title.lower() 
                   or keyword.lower() in book.author.lower() or keyword.lower() in book.genre.lower()]
        if results:
            for book in results:
                print(book)
        else:
            print("❌ No matching books found.")

    # --- Borrower Management ---
    def add_borrower(self, borrower):
        self.borrowers.append(borrower)
        print(f"✅ Borrower '{borrower.name}' added successfully.")

    def find_borrower(self, membership_id):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                return borrower
        return None

    def find_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    # --- Borrow / Return ---
    def borrow_book(self, membership_id, isbn):
        borrower = self.find_borrower(membership_id)
        book = self.find_book(isbn)
        if not borrower:
            print("❌ Borrower not found.")
            return
        if not book:
            print("❌ Book not found.")
            return
        if not book.is_available():
            print("❌ Book currently unavailable.")
            return

        due_date = datetime.now() + timedelta(days=14)
        borrower.borrowed_books.append((book, due_date))
        book.quantity -= 1
        print(f"📘 '{book.title}' borrowed by {borrower.name}. Due on {due_date.strftime('%Y-%m-%d')}")

    def return_book(self, membership_id, isbn):
        borrower = self.find_borrower(membership_id)
        if not borrower:
            print("❌ Borrower not found.")
            return

        for record in borrower.borrowed_books:
            book, due_date = record
            if book.isbn == isbn:
                borrower.borrowed_books.remove(record)
                book.quantity += 1
                print(f"✅ '{book.title}' returned successfully.")
                return
        print("❌ No record of this book being borrowed.")

    def list_all_books(self):
        if not self.books:
            print("📚 No books available in library.")
            return
        for book in self.books:
            print(book)

    def list_all_borrowers(self):
        if not self.borrowers:
            print("👥 No borrowers registered.")
            return
        for borrower in self.borrowers:
            print(borrower)
