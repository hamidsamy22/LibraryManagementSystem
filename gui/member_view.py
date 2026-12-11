import tkinter as tk
from tkinter import ttk, messagebox

from models.member import Member
from services.member_service import MemberService


class MemberView:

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
        self.service = MemberService()
        self.selected_member_id = None
        self.all_members = []

        self.setup_styles()
        self.create_widgets()
        self.load_members()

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
        )

        style.configure(
            "Treeview.Heading",
            background="#E8EDF5",
            foreground=self.NAVY,
            font=("Arial", 10, "bold"),
            padding=12,
        )

    def create_widgets(self):

        tk.Label(
            self.parent,
            text="Members Management",
            bg=self.BG,
            fg=self.NAVY,
            font=("Arial", 24, "bold"),
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            self.parent,
            text="Manage registered library members and their information.",
            bg=self.BG,
            fg=self.MUTED,
            font=("Arial", 10),
        ).pack(anchor="w", pady=(0, 20))

        # Form card
        form_card = tk.Frame(
            self.parent,
            bg=self.WHITE,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
        )
        form_card.pack(fill="x", pady=(0, 20))

        tk.Label(
            form_card,
            text="Member Information",
            bg=self.WHITE,
            fg=self.TEXT,
            font=("Arial", 14, "bold"),
        ).pack(anchor="w", padx=20, pady=18)

        form = tk.Frame(form_card, bg=self.WHITE)
        form.pack(fill="x", padx=20, pady=(0, 15))

        self.entries = {}

        fields = ["Name", "Phone", "Email"]

        for i, field in enumerate(fields):

            tk.Label(
                form,
                text=field,
                bg=self.WHITE,
                fg=self.TEXT,
                font=("Arial", 10, "bold"),
            ).grid(row=0, column=i, sticky="w", padx=10, pady=5)

            entry = tk.Entry(form, font=("Arial", 11), relief="solid", bd=1)

            entry.grid(row=1, column=i, sticky="ew", padx=10, pady=5, ipady=7)

            self.entries[field] = entry
            form.columnconfigure(i, weight=1)

        # Buttons
        buttons = tk.Frame(form_card, bg=self.WHITE)
        buttons.pack(anchor="w", padx=20, pady=(5, 18))

        self.make_button(buttons, "＋ Add Member", self.add_member, self.BLUE).pack(
            side="left", padx=5
        )

        self.make_button(buttons, "Update", self.update_member, self.GREEN).pack(
            side="left", padx=5
        )

        self.make_button(buttons, "Delete", self.delete_member, self.RED).pack(
            side="left", padx=5
        )

        self.make_button(buttons, "Clear", self.clear_fields, "#64748B").pack(
            side="left", padx=5
        )

        # Table heading and search
        toolbar = tk.Frame(self.parent, bg=self.BG)
        toolbar.pack(fill="x", pady=(0, 12))

        tk.Label(
            toolbar,
            text="All Members",
            bg=self.BG,
            fg=self.NAVY,
            font=("Arial", 15, "bold"),
        ).pack(side="left")

        self.search_entry = tk.Entry(
            toolbar, font=("Arial", 10), width=25, relief="solid", bd=1
        )
        self.search_entry.pack(side="right", ipady=6)
        self.search_entry.insert(0, "Search members...")
        self.search_entry.bind("<FocusIn>", self.clear_search_hint)
        self.search_entry.bind("<KeyRelease>", self.search_members)

        # Table
        table_card = tk.Frame(
            self.parent,
            bg=self.WHITE,
            highlightbackground="#E2E8F0",
            highlightthickness=1,
        )
        table_card.pack(fill="both", expand=True)

        columns = ("ID", "Name", "Phone", "Email")

        self.tree = ttk.Treeview(table_card, columns=columns, show="headings")

        widths = {"ID": 70, "Name": 200, "Phone": 150, "Email": 250}

        for column in columns:
            self.tree.heading(column, text=column)
            self.tree.column(
                column, width=widths[column], anchor="center" if column == "ID" else "w"
            )

        scrollbar = ttk.Scrollbar(
            table_card, orient="vertical", command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)

        scrollbar.pack(side="right", fill="y", padx=(0, 10), pady=10)

        self.tree.tag_configure("odd", background="#F1F5F9")
        self.tree.tag_configure("even", background="#FFFFFF")

        self.tree.bind("<<TreeviewSelect>>", self.select_member)

    def make_button(self, parent, text, command, color):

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

    def load_members(self):

        self.all_members = self.service.get_all_members()
        self.display_members(self.all_members)

    def display_members(self, members):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for index, member in enumerate(members):

            self.tree.insert(
                "",
                "end",
                values=(
                    member.get_member_id(),
                    member.get_name(),
                    member.get_phone(),
                    member.get_email(),
                ),
                tags=("even" if index % 2 == 0 else "odd",),
            )

    def clear_search_hint(self, event):

        if self.search_entry.get() == "Search members...":
            self.search_entry.delete(0, tk.END)

    def search_members(self, event=None):

        keyword = self.search_entry.get().strip().lower()

        if keyword == "search members...":
            keyword = ""

        filtered = [
            member
            for member in self.all_members
            if any(
                keyword in str(value).lower()
                for value in (
                    member.get_member_id(),
                    member.get_name(),
                    member.get_phone(),
                    member.get_email(),
                )
            )
        ]

        self.display_members(filtered)

    def add_member(self):

        name = self.entries["Name"].get().strip()
        phone = self.entries["Phone"].get().strip()
        email = self.entries["Email"].get().strip()

        if not name:
            messagebox.showerror("Error", "Member name is required!")
            return

        try:
            member = Member(None, name, phone, email)

            self.service.add_member(member)

            self.load_members()
            self.clear_fields()

            messagebox.showinfo("Success", "Member added successfully!")

        except Exception as error:
            messagebox.showerror("Database Error", str(error))

    def select_member(self, event=None):

        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0], "values")

        self.selected_member_id = int(values[0])

        fields = ["Name", "Phone", "Email"]

        for index, field in enumerate(fields):

            self.entries[field].delete(0, tk.END)
            self.entries[field].insert(0, values[index + 1])

    def update_member(self):

        if self.selected_member_id is None:
            messagebox.showwarning("Warning", "Please select a member first!")
            return

        name = self.entries["Name"].get().strip()
        phone = self.entries["Phone"].get().strip()
        email = self.entries["Email"].get().strip()

        if not name:
            messagebox.showerror("Error", "Member name is required!")
            return

        try:
            member = Member(self.selected_member_id, name, phone, email)

            self.service.update_member(member)

            self.load_members()
            self.clear_fields()

            messagebox.showinfo("Success", "Member updated successfully!")

        except Exception as error:
            messagebox.showerror("Database Error", str(error))

    def delete_member(self):

        if self.selected_member_id is None:
            messagebox.showwarning("Warning", "Please select a member first!")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete", "Are you sure you want to delete this member?"
        )

        if confirm:

            try:
                self.service.delete_member(self.selected_member_id)

                self.load_members()
                self.clear_fields()

                messagebox.showinfo("Success", "Member deleted successfully!")

            except Exception as error:
                messagebox.showerror(
                    "Cannot Delete Member",
                    "This member may have borrowing records.\n\n" + str(error),
                )

    def clear_fields(self):

        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.selected_member_id = None

        for selected in self.tree.selection():
            self.tree.selection_remove(selected)
