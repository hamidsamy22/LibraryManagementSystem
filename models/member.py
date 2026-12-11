class Member:
    def __init__(self, member_id, name, phone, email):
        # Encapsulation
        self.__member_id = member_id
        self.__name = name
        self.__phone = phone
        self.__email = email

    # Getters
    def get_member_id(self):
        return self.__member_id

    def get_name(self):
        return self.__name

    def get_phone(self):
        return self.__phone

    def get_email(self):
        return self.__email

    # Setters
    def set_name(self, name):
        self.__name = name

    def set_phone(self, phone):
        self.__phone = phone

    def set_email(self, email):
        self.__email = email

    # Display member information
    def display_info(self):
        return (
            f"Member ID: {self.__member_id}\n"
            f"Name: {self.__name}\n"
            f"Phone: {self.__phone}\n"
            f"Email: {self.__email}"
        )
