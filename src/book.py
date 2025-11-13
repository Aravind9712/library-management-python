# ----------------------------
# book.py
# ----------------------------
# This class represents a single Book in the Library.
# It stores book details and allows updating the quantity.

class Book:
    def __init__(self, title, author, isbn, genre, quantity):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.quantity = quantity  # number of copies available

    def update_quantity(self, new_quantity):
        """Update the number of available copies."""
        if new_quantity >= 0:
            self.quantity = new_quantity
        else:
            print("❌ Quantity cannot be negative.")

    def __str__(self):
        """String representation for easy display."""
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | Genre: {self.genre} | Available: {self.quantity}"
