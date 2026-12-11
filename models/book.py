class Books:
    def __init__(self, book_id, title, author, category, quantity):
        # Encapsulation
        self.__book_id = book_id
        self.__title = title
        self.__author = author
        self.__category = category
        self.__quantity = quantity

    # Getter
    def get_book_id(self):
        return self.__book_id

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def get_category(self):
        return self.__category

    def get_quantity(self):
        return self.__quantity

    ## Setter
    def set_title(self, title):
        self.__title = title

    def set_author(self, author):
        self.__author = author

    def set_category(self, category):
        self.__category = category

    def set_quantity(self, quantity):
        if quantity >= 0:
            self.__quantity = quantity
        else:
            raise ValueError("Quantity cannot be negative")

    def display_info(self):
        return (
            f"Book ID: {self.__book_id}\n"
            f"Title: {self.__title}\n"
            f"Author: {self.__author}\n"
            f"Category: {self.__category}\n"
            f"Quantity: {self.__quantity}"
        )
