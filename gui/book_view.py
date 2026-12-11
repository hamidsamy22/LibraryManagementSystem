import tkinter as tk
from tkinter import ttk, messagebox

from models.book import Books
from services.book_service import BookService


class BookView:

    NAVY = "#172B4D"
    BLUE = "#2563EB"
    BG = "#F4F6FA"
    WHITE = "#FFFFFF"
    TEXT = "#263449"
    MUTED = "#718096"
    GREEN = "#059669"
    RED = "#DC2626"

    def __init__(self, parent):

        self.parent = parent
        self.service = BookService()
        self.selected_book_id = None
        self.all_books = []

        self.setup_styles()
        self.create_widgets()
        self.load_books()

    # Table styling
    def setup_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground=self.TEXT,
            rowheight=38,
            fieldbackground="white",
            font=("Arial", 10),
            borderwidth=0,
        )

        style.configure(
            "Treeview.Heading",
            background="#E8EDF5",
            foreground=self.NAVY,
            font=("Arial", 10, "bold"),
            padding=12,
            relief="flat",
        )

        style.map(
            "Treeview",
            background=[("selected", self.BLUE)],
            foreground=[("selected", "white")],
        )

    def create_widgets(self):

        # Page heading
        tk.Label(
            self.parent,
            text="Book Management",
            bg=self.BG,
            fg=self.NAVY,
            font=("Arial", 24, "bold"),
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            self.parent,
            text="Manage your library books, inventory and book information.",
            bg=self.BG,
            fg=self.MUTED,
            font=("Arial", 10),
        ).pack(anchor="w", pady=(0, 20))

        # Input form card
        form_card = tk.Frame(
            self.parent,
            bg=self.WHITE,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
        )
        form_card.pack(fill="x", pady=(0, 20))

        tk.Label(
            form_card,
            text="Book Information",
            bg=self.WHITE,
            fg=self.TEXT,
            font=("Arial", 14, "bold"),
        ).pack(anchor="w", padx=20, pady=(18, 12))

        form = tk.Frame(form_card, bg=self.WHITE)
        form.pack(fill="x", padx=20, pady=(0, 15))

        self.entries = {}

        fields = ["Title", "Author", "Category", "Quantity"]

        for i, field in enumerate(fields):

            row = i // 2
            col = (i % 2) * 2

            tk.Label(
                form,
                text=field,
                bg=self.WHITE,
                fg=self.TEXT,
                font=("Arial", 10, "bold"),
            ).grid(row=row * 2, column=col, sticky="w", padx=(0, 12), pady=(8, 5))

            entry = tk.Entry(
                form,
                font=("Arial", 11),
                relief="solid",
                bd=1,
                bg="#FFFFFF",
                fg=self.TEXT,
                insertbackground=self.TEXT,
            )

            entry.grid(
                row=row * 2 + 1,
                column=col,
                sticky="ew",
                padx=(0, 25),
                pady=(0, 10),
                ipady=7,
            )

            self.entries[field] = entry

        form.columnconfigure(1, weight=1)
        form.columnconfigure(3, weight=1)

        # Action buttons
        actions = tk.Frame(form_card, bg=self.WHITE)
        actions.pack(anchor="w", padx=20, pady=(0, 18))

        self.create_button(actions, "＋ Add Book", self.add_book, self.BLUE).pack(
            side="left", padx=(0, 8)
        )

        self.create_button(actions, "✎ Update", self.update_book, self.GREEN).pack(
            side="left", padx=8
        )

        self.create_button(actions, "✕ Delete", self.delete_book, self.RED).pack(
            side="left", padx=8
        )

        self.create_button(actions, "Clear", self.clear_fields, "#64748B").pack(
            side="left", padx=8
        )

        # Books list header
        toolbar = tk.Frame(self.parent, bg=self.BG)
        toolbar.pack(fill="x", pady=(0, 12))

        tk.Label(
            toolbar,
            text="All Books",
            bg=self.BG,
            fg=self.NAVY,
            font=("Arial", 15, "bold"),
        ).pack(side="left")

        self.search_entry = tk.Entry(
            toolbar, font=("Arial", 10), width=28, relief="solid", bd=1
        )
        self.search_entry.pack(side="right", ipady=6)

        self.search_entry.insert(0, "Search books...")
        self.search_entry.bind("<FocusIn>", self.clear_search_hint)
        self.search_entry.bind("<KeyRelease>", self.search_books)

        # Table container
        table_card = tk.Frame(
            self.parent,
            bg=self.WHITE,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
        )
        table_card.pack(fill="both", expand=True)

        columns = ("ID", "Title", "Author", "Category", "Quantity")

        self.tree = ttk.Treeview(table_card, columns=columns, show="headings")

        widths = {
            "ID": 60,
            "Title": 200,
            "Author": 160,
            "Category": 130,
            "Quantity": 90,
        }

        for column in columns:

            self.tree.heading(column, text=column)

            self.tree.column(
                column,
                width=widths[column],
                anchor="center" if column in ("ID", "Quantity") else "w",
            )

        scrollbar = ttk.Scrollbar(
            table_card, orient="vertical", command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)

        scrollbar.pack(side="right", fill="y", pady=10, padx=(0, 10))

        self.tree.tag_configure("even", background="#FFFFFF")

        self.tree.tag_configure("odd", background="#F1F5F9")

        self.tree.bind("<<TreeviewSelect>>", self.select_book)

    # Reusable button
    def create_button(self, parent, text, command, color):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=self.NAVY,
            activeforeground="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=9,
        )

    # Load books
    def load_books(self):

        self.all_books = self.service.get_all_books()
        self.display_books(self.all_books)

    # Display books
    def display_books(self, books):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for index, book in enumerate(books):

            self.tree.insert(
                "",
                "end",
                values=(
                    book.get_book_id(),
                    book.get_title(),
                    book.get_author(),
                    book.get_category(),
                    book.get_quantity(),
                ),
                tags=("even" if index % 2 == 0 else "odd",),
            )

    # Search
    def clear_search_hint(self, event):

        if self.search_entry.get() == "Search books...":
            self.search_entry.delete(0, tk.END)

    def search_books(self, event=None):

        keyword = self.search_entry.get().strip().lower()

        if keyword == "search books...":
            keyword = ""

        filtered = []

        for book in self.all_books:

            values = [
                book.get_book_id(),
                book.get_title(),
                book.get_author(),
                book.get_category(),
                book.get_quantity(),
            ]

            if any(keyword in str(value).lower() for value in values):
                filtered.append(book)

        self.display_books(filtered)

    # Add book
    def add_book(self):

        try:

            title = self.entries["Title"].get().strip()
            author = self.entries["Author"].get().strip()
            category = self.entries["Category"].get().strip()
            quantity_text = self.entries["Quantity"].get().strip()

            if not title or not author or not quantity_text:
                messagebox.showerror(
                    "Validation Error", "Please enter the title, author and quantity."
                )
                return

            quantity = int(quantity_text)

            if quantity < 0:
                messagebox.showerror("Validation Error", "Quantity cannot be negative.")
                return

            book = Books(None, title, author, category, quantity)

            self.service.add_book(book)

            self.load_books()
            self.clear_fields()

            messagebox.showinfo("Success", "Book added successfully!")

        except ValueError:

            messagebox.showerror(
                "Invalid Input", "Quantity must be a valid whole number."
            )

    # Select book
    def select_book(self, event=None):

        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0], "values")

        self.selected_book_id = int(values[0])

        fields = ["Title", "Author", "Category", "Quantity"]

        for index, field in enumerate(fields):

            self.entries[field].delete(0, tk.END)
            self.entries[field].insert(0, values[index + 1])

    # Update book
    def update_book(self):

        if self.selected_book_id is None:

            messagebox.showwarning("Selection Required", "Please select a book first.")
            return

        try:

            title = self.entries["Title"].get().strip()
            author = self.entries["Author"].get().strip()
            category = self.entries["Category"].get().strip()
            quantity = int(self.entries["Quantity"].get().strip())

            if not title or not author or quantity < 0:
                raise ValueError

            book = Books(self.selected_book_id, title, author, category, quantity)

            self.service.update_book(book)

            self.load_books()
            self.clear_fields()

            messagebox.showinfo("Success", "Book updated successfully!")

        except ValueError:

            messagebox.showerror(
                "Invalid Input", "Please enter valid book information."
            )

    # Delete book
    def delete_book(self):

        if self.selected_book_id is None:

            messagebox.showwarning("Selection Required", "Please select a book first.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this book?"
        )

        if confirm:

            self.service.delete_book(self.selected_book_id)

            self.load_books()
            self.clear_fields()

            messagebox.showinfo("Success", "Book deleted successfully!")

    # Clear fields
    def clear_fields(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.selected_book_id = None

        for selected in self.tree.selection():
            self.tree.selection_remove(selected)
