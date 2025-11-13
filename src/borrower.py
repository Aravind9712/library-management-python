# ----------------------------
# borrower.py
# ----------------------------
# This class represents a Borrower (Library Member).
# It tracks borrower details and borrowed books.

class Borrower:
    def __init__(self, name, contact, membership_id):
        self.name = name
        self.contact = contact
        self.membership_id = membership_id
        self.borrowed_books = []  # list of (Book, due_date)

    def update_contact(self, new_contact):
        self.contact = new_contact

    def __str__(self):
        return f"{self.name} (ID: {self.membership_id}) | Contact: {self.contact}"
