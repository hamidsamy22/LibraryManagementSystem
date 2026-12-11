import tkinter as tkk
from pathlib import Path
from database.db_connection import create_tables
from gui.main_window import MainWindow


class LibraryApp(tkk.Tk):

    def __init__(self):
        super().__init__()

        # Window settings
        self.title("Library Management System")
        self.geometry("900x600")

        icon_path = Path(__file__).resolve().parent / "library.ico"

        # Create database tables
        create_tables()

        # Build the interface
        self.create_widgets()

    def create_widgets(self):

        # Main title
        title = tkk.Label(
            self, text="Library Management System", font=("Arial", 22, "bold")
        )
        title.pack(pady=30)

        # Welcome message
        welcome = tkk.Label(self, text="Welcome to the Library!", font=("Arial", 14))
        welcome.pack(pady=10)

        # Buttons
        tkk.Button(self, text="Manage Books").pack(pady=10)

        tkk.Button(self, text="Manage Members").pack(pady=10)

        tkk.Button(self, text="Borrow / Return Books").pack(pady=10)


if __name__ == "__main__":

    # Initialize database
    create_tables()

    # Create application window
    root = tkk.Tk()

    # Load redesigned interface
    app = MainWindow(root)

    # Start application
    root.mainloop()
