class Borrowing:

    def __init__(
        self, borrowing_id, book_id, member_id, borrow_date, return_date, status
    ):
        # Encapsulation
        self.__borrowing_id = borrowing_id
        self.__book_id = book_id
        self.__member_id = member_id
        self.__borrow_date = borrow_date
        self.__return_date = return_date
        self.__status = status

    # Getters
    def get_borrowing_id(self):
        return self.__borrowing_id

    def get_book_id(self):
        return self.__book_id

    def get_member_id(self):
        return self.__member_id

    def get_borrow_date(self):
        return self.__borrow_date

    def get_return_date(self):
        return self.__return_date

    def get_status(self):
        return self.__status

    # Setters
    def set_return_date(self, return_date):
        self.__return_date = return_date

    def set_status(self, status):
        self.__status = status

    # Display information
    def display_info(self):
        return (
            f"Borrowing ID: {self.__borrowing_id}\n"
            f"Book ID: {self.__book_id}\n"
            f"Member ID: {self.__member_id}\n"
            f"Borrow Date: {self.__borrow_date}\n"
            f"Return Date: {self.__return_date}\n"
            f"Status: {self.__status}"
        )
