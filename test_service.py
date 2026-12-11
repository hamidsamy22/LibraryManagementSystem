from models.book import Books
from services.book_service import BookService

service = BookService()

# Create a Book object
book1 = Books(None, "Python Programming", "John Smith", "Programming", 5)

# Add book to database
service.add_book(book1)


# Display all books
books = service.get_all_books()

print("\n--- ALL BOOKS ---")

for book in books:
    print(book.display_info())
    print("----------------")
