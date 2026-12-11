from services.borrowing_service import BorrowingService

service = BorrowingService()

# Return the first borrowing record
service.return_book(1)

# Display all borrowing records
print("\nUpdated Borrowing Records:")
service.get_all_borrowings()
