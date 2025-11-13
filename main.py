# ----------------------------
# main.py
# ----------------------------
# Entry point of the Library Management System
# Provides a simple text-based user interface.

from src.book import Book
from src.borrower import Borrower
from src.library import Library

def main():
    library = Library()

    while True:
        print("\n===== 📚 LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Add Borrower")
        print("4. View Borrowers")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Search Books")
        print("8. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == '1':
                title = input("Enter title: ")
                author = input("Enter author: ")
                isbn = input("Enter ISBN: ")
                genre = input("Enter genre: ")
                quantity = int(input("Enter quantity: "))
                library.add_book(Book(title, author, isbn, genre, quantity))

            elif choice == '2':
                library.list_all_books()

            elif choice == '3':
                name = input("Enter borrower name: ")
                contact = input("Enter contact: ")
                membership_id = input("Enter membership ID: ")
                library.add_borrower(Borrower(name, contact, membership_id))

            elif choice == '4':
                library.list_all_borrowers()

            elif choice == '5':
                mid = input("Enter membership ID: ")
                isbn = input("Enter ISBN of the book: ")
                library.borrow_book(mid, isbn)

            elif choice == '6':
                mid = input("Enter membership ID: ")
                isbn = input("Enter ISBN of the book: ")
                library.return_book(mid, isbn)

            elif choice == '7':
                keyword = input("Enter keyword (title/author/genre): ")
                library.search_books(keyword)

            elif choice == '8':
                print("👋 Exiting... Thank you!")
                break

            else:
                print("❌ Invalid choice. Please try again.")

        except Exception as e:
            print(f"⚠️ Error: {e}")

if __name__ == "__main__":
    main()
