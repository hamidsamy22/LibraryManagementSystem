from models.book import Books

book1 = Books(1, "Python Basics", "John Smith", "Programming", 5)
print(book1.display_info())
print("Book Title:", book1.get_title())
book1.set_quantity(10)
print("Update Quantity:", book1.get_quantity())
