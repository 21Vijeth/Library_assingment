import os
import csv
from library_manager import LibraryManager, Book, BookAPIService, ReportGenerator

# Define where the CSV lives (project root)
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_FILE = os.path.join(ROOT_DIR, 'reading_log.csv')


def create_dummy_csv():
    """Helper to create a CSV file if it's missing or empty."""

    # Check if file needs to be created (if it's missing OR has 0 bytes)
    should_create = False
    if not os.path.exists(CSV_FILE):
        should_create = True
    elif os.path.getsize(CSV_FILE) == 0:
        should_create = True

    if should_create:
        try:
            # encoding='utf-8' ensures characters handle correctly
            with open(CSV_FILE, "w", newline="", encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(["StudentName", "BookTitle", "Date"])
                writer.writerow(["Alice", "The Hobbit", "2023-10-01"])
                writer.writerow(["Bob", "Harry Potter", "2023-10-02"])
                writer.writerow(["Charlie", "The Hobbit", "2023-10-03"])
            print(f"📝 Created dummy CSV at {CSV_FILE}")
        except Exception as e:
            print(f"❌ Error writing CSV: {e}")
    else:
        # Optional: Print this to know it found an existing file
        # print(f"ℹ️ Using existing CSV at {CSV_FILE}")
        pass


def main():
    manager = LibraryManager()
    create_dummy_csv()  # Auto-create CSV for testing purposes

    while True:
        print("\n📚 === LIBRARY MANAGER SYSTEM ===")
        print("1. List Books")
        print("2. Add Book Manually")
        print("3. Add Book via API (ISBN Fetch)")
        print("4. Search Books")
        print("5. Generate Classroom Report (CSV)")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == '1':
            manager.list_books()

        elif choice == '2':
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            isbn = input("Enter ISBN: ")
            cat = input("Enter Category: ")
            manager.add_book(Book(title, author, isbn, cat))

        elif choice == '3':
            isbn = input("Enter ISBN to fetch (e.g., 9780140328721): ")
            book = BookAPIService.fetch_by_isbn(isbn)
            if book:
                print(f"Found: {book}")
                if input("Add this book? (y/n): ").lower() == 'y':
                    manager.add_book(book)

        elif choice == '4':
            query = input("Enter search term: ")
            results = manager.search_books(query)
            for res in results:
                print(res)

        elif choice == '5':
            ReportGenerator.generate_report(CSV_FILE)

        elif choice == '6':
            print("Goodbye! 👋")
            break


if __name__ == "__main__":
    main()