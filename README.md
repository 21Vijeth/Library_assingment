# Library Management System

A console-based Python application for managing a personal library, inspired by a weekend assignment. This system allows you to organize your books, fetch details from an API, and generate reports.

## ✨ Features

*   **Book Management:** Add, list, and search for books by title or author.
*   **JSON Persistence:** Automatically saves and loads your library data to `src/data/library.json`.
*   **API Integration:** Fetch book details (title, author, category) by ISBN using the Open Library API.
*   **CSV Report Generation:** Processes a `reading_log.csv` file to identify and report on the most popular books read in a "classroom" setting.

## 🚀 Getting Started

### 📂 Project Structure

```
library_assignment/
│
├── src/
│   ├── data/
│   │   └── library.json       # Auto-created/managed by the system
│   ├── library_manager.py     # Core logic: Book, LibraryManager, API, Report classes
│   └── main.py                # Application entry point
│
├── reading_log.csv            # Auto-created dummy CSV for reports
└── requirements.txt           # Project dependencies
```

### Prerequisites

*   Python 3.11 installed on your system.

### Installation

1.  **Clone the repository** (or create the file structure manually).
2.  **Navigate to the project's root directory** (`library_assignment/`).
3.  **Install the required Python packages:**
    ```bash
    pip install -r requirements.txt
    ```

### How to Run

1.  From the `library_assignment/` directory, execute the main script:
    ```bash
    python src/main.py
    ```
2.  Follow the on-screen menu to interact with the library system.

## 📝 Usage Examples

*   **Add Book via API:** Select option `3` and try ISBN `9780547928227` (The Hobbit) to see API fetching in action.
*   **Generate Report:** Select option `5`. A dummy `reading_log.csv` will be created in the project root if it doesn't exist or is empty, demonstrating the report functionality. You can modify this CSV to see different report outputs.

---