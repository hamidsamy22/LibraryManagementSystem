from database.db_connection import get_connection
from models.book import Books


class BookService:
    def add_book(self, book):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO books (title, author, category, quantity)
            VALUES (?, ?, ?, ?)
        """,
            (
                book.get_title(),
                book.get_author(),
                book.get_category(),
                book.get_quantity(),
            ),
        )
        connection.commit()
        connection.close()
        print("Book added Successfully")

    def get_all_books(self):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM books")
        rows = cursor.fetchall()
        connection.close()
        books = []
        for row in rows:
            book = Books(row[0], row[1], row[2], row[3], row[4])
            books.append(book)
        return books

    def update_book(self, book):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            """UPDATE books SET title =?,author =?, category =?,quantity =? WHERE book_id =?""",
            (
                book.get_title(),
                book.get_author(),
                book.get_category(),
                book.get_quantity(),
                book.get_book_id(),
            ),
        )

        connection.commit()
        connection.close()

        print("Book updated successfully!")

    def delete_book(self, book_id):

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM books WHERE book_id = ?
        """,
            (book_id,),
        )

        connection.commit()

        deleted = cursor.rowcount

        connection.close()

        if deleted:
            print("Book deleted successfully!")
        else:
            print("Book not found!")

    def get_total_books(self):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM books")
        result = cursor.fetchone()[0]

        connection.close()
        return result

    def get_total_copies(self):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT SUM(quantity) FROM books")
        result = cursor.fetchone()[0] or 0

        connection.close()
        return result
