import tkinter as tk
from tkinter import ttk, messagebox

from services.borrowing_service import BorrowingService
from services.book_service import BookService
from services.member_service import MemberService


class BorrowingView:

    BG = "#F4F6FA"
    WHITE = "#FFFFFF"
    NAVY = "#172B4D"
    BLUE = "#2563EB"
    GREEN = "#059669"
    RED = "#DC2626"
    MUTED = "#718096"

    def __init__(self, parent):

        self.parent = parent

        self.borrowing_service = BorrowingService()
        self.book_service = BookService()
        self.member_service = MemberService()

        self.books_map = {}
        self.members_map = {}
        self.selected_borrowing_id = None

        self.setup_styles()
        self.create_widgets()

        self.load_books()
        self.load_members()
        self.load_borrowings()

    def setup_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=self.WHITE,
            foreground=self.NAVY,
            rowheight=38,
            fieldbackground=self.WHITE,
            font=("Arial", 10),
        )

        style.configure(
            "Treeview.Heading",
            background="#E8EDF5",
            foreground=self.NAVY,
            font=("Arial", 10, "bold"),
            padding=10,
        )

    def create_widgets(self):

        # Title
        tk.Label(
            self.parent,
            text="Borrowing & Returning Books",
            bg=self.BG,
            fg=self.NAVY,
            font=("Arial", 24, "bold"),
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            self.parent,
            text="Manage book borrowing and returning operations.",
            bg=self.BG,
            fg=self.MUTED,
            font=("Arial", 10),
        ).pack(anchor="w", pady=(0, 20))

        # Borrowing form
        form_card = tk.Frame(
            self.parent,
            bg=self.WHITE,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
        )
        form_card.pack(fill="x", pady=(0, 20))

        tk.Label(
            form_card,
            text="New Borrowing",
            bg=self.WHITE,
            fg=self.NAVY,
            font=("Arial", 14, "bold"),
        ).pack(anchor="w", padx=20, pady=15)

        form = tk.Frame(form_card, bg=self.WHITE)
        form.pack(fill="x", padx=20, pady=10)

        # Book dropdown
        tk.Label(
            form,
            text="Select Book",
            bg=self.WHITE,
            fg=self.NAVY,
            font=("Arial", 10, "bold"),
        ).grid(row=0, column=0, sticky="w", padx=10, pady=5)

        self.book_combo = ttk.Combobox(form, state="readonly", font=("Arial", 11))
        self.book_combo.grid(row=1, column=0, sticky="ew", padx=10, pady=5, ipady=5)

        # Member dropdown
        tk.Label(
            form,
            text="Select Member",
            bg=self.WHITE,
            fg=self.NAVY,
            font=("Arial", 10, "bold"),
        ).grid(row=0, column=1, sticky="w", padx=10, pady=5)

        self.member_combo = ttk.Combobox(form, state="readonly", font=("Arial", 11))
        self.member_combo.grid(row=1, column=1, sticky="ew", padx=10, pady=5, ipady=5)

        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)

        # Buttons
        buttons = tk.Frame(form_card, bg=self.WHITE)
        buttons.pack(anchor="w", padx=20, pady=15)

        tk.Button(
            buttons,
            text="Borrow Book",
            command=self.borrow_book,
            bg=self.BLUE,
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=9,
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="Return Selected Book",
            command=self.return_book,
            bg=self.GREEN,
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=9,
        ).pack(side="left", padx=5)

        tk.Button(
            buttons,
            text="Refresh",
            command=self.refresh_data,
            bg="#64748B",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=18,
            pady=9,
        ).pack(side="left", padx=5)

        # Table
        tk.Label(
            self.parent,
            text="Borrowing Records",
            bg=self.BG,
            fg=self.NAVY,
            font=("Arial", 15, "bold"),
        ).pack(anchor="w", pady=(0, 12))

        table_card = tk.Frame(
            self.parent,
            bg=self.WHITE,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
        )
        table_card.pack(fill="both", expand=True)

        columns = ("ID", "Book", "Member", "Borrow Date", "Return Date", "Status")

        self.tree = ttk.Treeview(table_card, columns=columns, show="headings")

        widths = {
            "ID": 60,
            "Book": 170,
            "Member": 170,
            "Borrow Date": 120,
            "Return Date": 120,
            "Status": 100,
        }

        for column in columns:
            self.tree.heading(column, text=column)
            self.tree.column(column, width=widths[column], anchor="center")

        scrollbar = ttk.Scrollbar(
            table_card, orient="vertical", command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)

        scrollbar.pack(side="right", fill="y", padx=(0, 10), pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.select_borrowing)

    # Load books into dropdown
    def load_books(self):

        books = self.book_service.get_all_books()

        self.books_map = {}

        for book in books:

            book_id = book.get_book_id()
            title = book.get_title()
            quantity = book.get_quantity()

            display = f"{book_id} - {title} (Available: {quantity})"

            self.books_map[display] = book_id

        self.book_combo["values"] = list(self.books_map.keys())

    # Load members into dropdown
    def load_members(self):

        members = self.member_service.get_all_members()

        self.members_map = {}

        for member in members:

            member_id = member.get_member_id()
            name = member.get_name()

            display = f"{member_id} - {name}"

            self.members_map[display] = member_id

        self.member_combo["values"] = list(self.members_map.keys())

    # Borrow a book
    def borrow_book(self):

        selected_book = self.book_combo.get()
        selected_member = self.member_combo.get()

        if not selected_book or not selected_member:
            messagebox.showwarning("Warning", "Please select a book and a member!")
            return

        book_id = self.books_map[selected_book]
        member_id = self.members_map[selected_member]

        success, message = self.borrowing_service.borrow_book(book_id, member_id)

        if success:

            messagebox.showinfo("Success", message)

            self.refresh_data()

            self.book_combo.set("")
            self.member_combo.set("")

        else:

            messagebox.showerror("Borrowing Error", message)

    # Select borrowing record
    def select_borrowing(self, event=None):

        selected = self.tree.selection()

        if not selected:
            self.selected_borrowing_id = None
            return

        values = self.tree.item(selected[0], "values")

        self.selected_borrowing_id = int(values[0])

    # Return a book
    def return_book(self):

        if self.selected_borrowing_id is None:

            messagebox.showwarning("Warning", "Please select a borrowing record!")
            return

        confirm = messagebox.askyesno(
            "Confirm Return", "Are you sure you want to return this book?"
        )

        if not confirm:
            return

        success, message = self.borrowing_service.return_book(
            self.selected_borrowing_id
        )

        if success:

            messagebox.showinfo("Success", message)
            self.refresh_data()

        else:

            messagebox.showerror("Return Error", message)

    # Load borrowing records
    def load_borrowings(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        records = self.borrowing_service.get_all_borrowings()

        for record in records:

            self.tree.insert(
                "",
                "end",
                values=(
                    record[0],
                    record[1],
                    record[2],
                    record[3],
                    record[4] or "-",
                    record[5],
                ),
            )

    # Refresh everything
    def refresh_data(self):

        self.load_books()
        self.load_members()
        self.load_borrowings()

        self.selected_borrowing_id = None
