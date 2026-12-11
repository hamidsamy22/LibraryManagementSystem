from database.db_connection import get_connection
from datetime import date


class BorrowingService:

    def borrow_book(self, book_id, member_id):

        connection = get_connection()

        try:
            cursor = connection.cursor()
            cursor.execute("BEGIN IMMEDIATE")

            # Check book
            cursor.execute("SELECT quantity FROM books WHERE book_id = ?", (book_id,))
            book = cursor.fetchone()

            if book is None:
                connection.rollback()
                return False, "Book not found!"

            if book[0] <= 0:
                connection.rollback()
                return False, "Book is not available!"

            # Check member
            cursor.execute(
                "SELECT member_id FROM members WHERE member_id = ?", (member_id,)
            )
            member = cursor.fetchone()

            if member is None:
                connection.rollback()
                return False, "Member not found!"

            # Create borrowing record
            cursor.execute(
                """
                INSERT INTO borrowings
                (book_id, member_id, borrow_date, status)
                VALUES (?, ?, ?, 'Borrowed')
                """,
                (book_id, member_id, date.today().isoformat()),
            )

            # Decrease quantity
            cursor.execute(
                """
                UPDATE books
                SET quantity = quantity - 1
                WHERE book_id = ? AND quantity > 0
                """,
                (book_id,),
            )

            if cursor.rowcount == 0:
                connection.rollback()
                return False, "Book is not available!"

            connection.commit()
            return True, "Book borrowed successfully!"

        except Exception as e:
            connection.rollback()
            return False, f"Error borrowing book: {e}"

        finally:
            connection.close()

    def return_book(self, borrowing_id):

        connection = get_connection()

        try:
            cursor = connection.cursor()
            cursor.execute("BEGIN IMMEDIATE")

            cursor.execute(
                """
                SELECT book_id, status
                FROM borrowings
                WHERE borrowing_id = ?
                """,
                (borrowing_id,),
            )

            borrowing = cursor.fetchone()

            if borrowing is None:
                connection.rollback()
                return False, "Borrowing record not found!"

            book_id, status = borrowing

            if status == "Returned":
                connection.rollback()
                return False, "This book has already been returned!"

            cursor.execute(
                """
                UPDATE borrowings
                SET return_date = ?, status = 'Returned'
                WHERE borrowing_id = ? AND status = 'Borrowed'
                """,
                (date.today().isoformat(), borrowing_id),
            )

            if cursor.rowcount == 0:
                connection.rollback()
                return False, "Borrowing record is already returned!"

            cursor.execute(
                """
                UPDATE books
                SET quantity = quantity + 1
                WHERE book_id = ?
                """,
                (book_id,),
            )

            connection.commit()
            return True, "Book returned successfully!"

        except Exception as e:
            connection.rollback()
            return False, f"Error returning book: {e}"

        finally:
            connection.close()

    def get_all_borrowings(self):

        connection = get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    br.borrowing_id,
                    b.title,
                    m.name,
                    br.borrow_date,
                    br.return_date,
                    br.status
                FROM borrowings br
                JOIN books b ON br.book_id = b.book_id
                JOIN members m ON br.member_id = m.member_id
                ORDER BY br.borrowing_id DESC
                """)

            return cursor.fetchall()

        except Exception as e:
            print(f"Error retrieving borrowings: {e}")
            return []

        finally:
            connection.close()

    def get_total_borrowed(self):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM borrowings
            WHERE status = 'Borrowed'
            """)

        result = cursor.fetchone()[0]

        connection.close()
        return result
