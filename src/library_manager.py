import json
import csv
import requests
import os
from typing import List, Dict, Optional

# Constants for paths
# This ensures we find the 'data' folder relative to this script,
# no matter where you run the command from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
JSON_FILE = os.path.join(DATA_DIR, 'library.json')


# ==========================================
# 1. The Core Book Class
# ==========================================
class Book:
    def __init__(self, title: str, author: str, isbn: str, category: str):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.category = category

    def to_dict(self) -> Dict:
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "category": self.category
        }

    @classmethod
    def from_dict(cls, data: Dict):
        return cls(data["title"], data["author"], data["isbn"], data["category"])

    def __str__(self):
        return f"[{self.category}] '{self.title}' by {self.author} (ISBN: {self.isbn})"


# ==========================================
# 2. Library Manager (Data Persistence)
# ==========================================
class LibraryManager:
    def __init__(self):
        self.storage_file = JSON_FILE
        self.books: List[Book] = []
        self._ensure_data_dir()
        self.load_data()

    def _ensure_data_dir(self):
        """Creates the src/data folder if it doesn't exist."""
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)

    def load_data(self):
        if not os.path.exists(self.storage_file):
            return

        try:
            with open(self.storage_file, 'r') as f:
                data = json.load(f)
                self.books = [Book.from_dict(item) for item in data]
        except (json.JSONDecodeError, IOError):
            print("⚠️ Storage file corrupted or empty. Starting fresh.")
            self.books = []

    def save_data(self):
        with open(self.storage_file, 'w') as f:
            json.dump([book.to_dict() for book in self.books], f, indent=4)
        print("💾 Library saved.")

    def add_book(self, book: Book):
        self.books.append(book)
        self.save_data()
        print(f"✅ Added: {book.title}")

    def search_books(self, query: str):
        return [
            b for b in self.books
            if query.lower() in b.title.lower() or query.lower() in b.author.lower()
        ]

    def list_books(self):
        if not self.books:
            print("📭 Library is empty.")
            return
        print("\n--- Current Library ---")
        for idx, book in enumerate(self.books, 1):
            print(f"{idx}. {book}")
        print("-----------------------")


# ==========================================
# 3. API Service
# ==========================================
class BookAPIService:
    @staticmethod
    def fetch_by_isbn(isbn: str) -> Optional[Book]:
        url = f"https://openlibrary.org/api/books?bibkeys=ISBN:{isbn}&format=json&jscmd=data"
        try:
            print(f"🌐 Fetching data for ISBN {isbn}...")
            response = requests.get(url)
            data = response.json()

            key = f"ISBN:{isbn}"
            if key in data:
                book_data = data[key]
                title = book_data.get("title", "Unknown Title")
                authors = ", ".join([a['name'] for a in book_data.get("authors", [{'name': 'Unknown'}])])
                subjects = book_data.get("subjects", [{"name": "General"}])
                category = subjects[0]['name'] if subjects else "General"

                return Book(title, authors, isbn, category)
            else:
                print("❌ Book not found in API.")
                return None
        except Exception as e:
            print(f"❌ API Error: {e}")
            return None


# ==========================================
# 4. Report Generator (CSV)
# ==========================================
class ReportGenerator:
    @staticmethod
    def generate_report(csv_path: str):
        if not os.path.exists(csv_path):
            print(f"❌ CSV file not found at: {csv_path}")
            return

        reading_counts = {}
        try:
            with open(csv_path, mode='r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    book = row['BookTitle'].strip()
                    reading_counts[book] = reading_counts.get(book, 0) + 1

            print("\n📊 --- Classroom Reading Report ---")
            if not reading_counts:
                print("No data found.")
                return

            sorted_books = sorted(reading_counts.items(), key=lambda x: x[1], reverse=True)
            print(f"🏆 Most Popular Book: '{sorted_books[0][0]}' ({sorted_books[0][1]} reads)")

            print("\nAll Books Read:")
            for book, count in sorted_books:
                print(f"- {book}: {count} students")
        except Exception as e:
            print(f"Error processing CSV: {e}")