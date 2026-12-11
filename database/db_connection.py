import sqlite3


def get_connection():
    connection = sqlite3.connect("library.db")

    # Enable foreign key constraints
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def create_tables():

    connection = get_connection()
    # The cursor allows us to execute SQL commands.
    cursor = connection.cursor()

    # Books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT,
            quantity INTEGER NOT NULL DEFAULT 0
                CHECK(quantity >= 0)
        )
    """)

    # Members table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS members (
            member_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT
        )
    """)

    # Borrowings table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS borrowings (
            borrowing_id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            borrow_date TEXT NOT NULL,
            return_date TEXT,
            status TEXT NOT NULL DEFAULT 'Borrowed',

            FOREIGN KEY (book_id)
                REFERENCES books(book_id),

            FOREIGN KEY (member_id)
                REFERENCES members(member_id)
        )
    """)

    connection.commit()
    connection.close()

    print("Database and tables created successfully!")


def clear_library_data():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Delete borrowing records first (foreign key dependencies)
        cursor.execute("DELETE FROM borrowings")

        # Delete all books and members
        cursor.execute("DELETE FROM books")
        cursor.execute("DELETE FROM members")

        # Reset auto-increment counters
        cursor.execute("""
            DELETE FROM sqlite_sequence
            WHERE name IN ('books', 'members', 'borrowings')
        """)

        connection.commit()
        print("All books, members, and borrowing records deleted!")

    except Exception as e:
        connection.rollback()
        print("Error:", e)

    finally:
        connection.close()
