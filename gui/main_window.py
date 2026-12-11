import tkinter as tk
from tkinter import ttk
from gui.book_view import BookView
from gui.member_view import MemberView
from gui.borrowing_view import BorrowingView
from services.book_service import BookService
from services.member_service import MemberService
from services.borrowing_service import BorrowingService


class MainWindow:

    NAVY = "#172B4D"
    BLUE = "#2563EB"
    BG = "#F4F6FA"
    WHITE = "#FFFFFF"
    TEXT = "#263449"
    MUTED = "#718096"

    def __init__(self, root):
        self.root = root
        self.book_service = BookService()
        self.member_service = MemberService()
        self.borrowing_service = BorrowingService()
        self.borrowing_service = BorrowingService()
        self.root.title("Library Management System")
        self.root.geometry("1200x750")
        self.root.minsize(950, 600)
        self.root.configure(bg=self.BG)

        self.setup_styles()
        self.create_layout()
        self.show_dashboard()

    def show_members(self):
        self.clear_content()
        MemberView(self.content)

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground=self.TEXT,
            rowheight=35,
            fieldbackground="white",
            font=("Arial", 10),
        )

        style.configure(
            "Treeview.Heading",
            background="#E8EDF5",
            foreground=self.TEXT,
            font=("Arial", 10, "bold"),
            padding=10,
        )

    def create_layout(self):

        # Sidebar
        self.sidebar = tk.Frame(self.root, bg=self.NAVY, width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="📚  LIBRARY",
            bg=self.NAVY,
            fg="white",
            font=("Arial", 19, "bold"),
            pady=30,
        ).pack()

        tk.Label(
            self.sidebar,
            text="MANAGEMENT MENU",
            bg=self.NAVY,
            fg="#94A3B8",
            font=("Arial", 9, "bold"),
        ).pack(anchor="w", padx=20, pady=(15, 12))

        menu = [
            ("⌂", "Dashboard", self.show_dashboard),
            ("▤", "Books", self.show_books),
            ("♙", "Members", self.show_members),
            ("⇄", "Borrow / Return", self.show_borrowing),
            ("◷", "History", self.show_history),
        ]

        for icon, name, command in menu:

            btn = tk.Button(
                self.sidebar,
                text=f"   {icon}   {name}",
                command=command,
                bg=self.NAVY,
                fg="white",
                activebackground=self.BLUE,
                activeforeground="white",
                font=("Arial", 11),
                anchor="w",
                relief="flat",
                cursor="hand2",
                padx=15,
                pady=14,
            )
            btn.pack(fill="x", padx=10, pady=3)

        tk.Button(
            self.sidebar,
            text="   ✕   Exit Application",
            command=self.root.destroy,
            bg=self.NAVY,
            fg="#FCA5A5",
            activebackground="#991B1B",
            activeforeground="white",
            font=("Arial", 11),
            anchor="w",
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=14,
        ).pack(side="bottom", fill="x", padx=10, pady=20)

        # Main area
        self.main_area = tk.Frame(self.root, bg=self.BG)
        self.main_area.pack(side="right", expand=True, fill="both")

        # Top header
        header = tk.Frame(self.main_area, bg=self.WHITE, height=75)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Library Management System",
            bg=self.WHITE,
            fg=self.TEXT,
            font=("Arial", 17, "bold"),
        ).pack(side="left", padx=30, pady=20)

        tk.Label(
            header,
            text="ADMIN PANEL",
            bg=self.WHITE,
            fg=self.BLUE,
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=30)

        # Page content
        self.content = tk.Frame(self.main_area, bg=self.BG)
        self.content.pack(expand=True, fill="both", padx=30, pady=25)

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def create_card(self, parent, title, value, color):

        card = tk.Frame(
            parent, bg=self.WHITE, highlightbackground="#E2E8F0", highlightthickness=1
        )

        tk.Label(
            card, text=title, bg=self.WHITE, fg=self.MUTED, font=("Arial", 11)
        ).pack(anchor="w", padx=20, pady=(20, 8))

        tk.Label(
            card, text=value, bg=self.WHITE, fg=color, font=("Arial", 25, "bold")
        ).pack(anchor="w", padx=20, pady=(0, 20))

        return card

    def show_dashboard(self):
        self.clear_content()

        total_books = self.book_service.get_total_books()
        total_copies = self.book_service.get_total_copies()
        total_members = self.member_service.get_total_members()
        borrowed_books = self.borrowing_service.get_total_borrowed()

        tk.Label(
            self.content,
            text="Dashboard",
            font=("Arial", 24, "bold"),
            bg=self.BG,
            fg=self.TEXT,
        ).pack(anchor="w", padx=25, pady=20)

        stats = [
            ("Total Books", total_books),
            ("Total Copies", total_copies),
            ("Total Members", total_members),
            ("Borrowed Books", borrowed_books),
        ]

        cards_frame = tk.Frame(self.content, bg=self.BG)
        cards_frame.pack(fill="x", padx=25, pady=10)

        for title, value in stats:
            card = tk.Frame(cards_frame, bg=self.WHITE, padx=25, pady=25)
            card.pack(side="left", fill="both", expand=True, padx=8)

            tk.Label(
                card, text=title, font=("Arial", 12), bg=self.WHITE, fg=self.MUTED
            ).pack(anchor="w")

            tk.Label(
                card,
                text=str(value),
                font=("Arial", 26, "bold"),
                bg=self.WHITE,
                fg=self.BLUE,
            ).pack(anchor="w", pady=10)

    def show_books(self):
        self.clear_content()
        BookView(self.content)

    def show_page(self, page_name):
        self.clear_content()

        tk.Label(
            self.content,
            text=page_name,
            bg=self.BG,
            fg=self.TEXT,
            font=("Arial", 24, "bold"),
        ).pack(anchor="w", pady=20)

        tk.Label(
            self.content,
            text=f"{page_name} section",
            bg=self.BG,
            fg=self.MUTED,
            font=("Arial", 12),
        ).pack(anchor="w")

    def show_borrowing(self):
        self.clear_content()
        BorrowingView(self.content)

    def show_history(self):
        self.clear_content()
        BorrowingView(self.content)


if __name__ == "__main__":
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()
