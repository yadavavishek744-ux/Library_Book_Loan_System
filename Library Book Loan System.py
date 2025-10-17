import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta

# -------------------------------
# CLASS: StudentBookLoan
# -------------------------------
class StudentBookLoan:
    def __init__(self, sid, name, book_id, book_name, loan_days):
        self.sid = sid
        self.name = name
        self.book_id = book_id
        self.book_name = book_name
        self.loan_days = loan_days
        self.loan_date = datetime.today()
        self.due_date = self.loan_date + timedelta(days=loan_days)
        self.returned = False
        self.return_date = None

    def get_status(self):
        if self.returned:
            return "Returned"
        days_left = (self.due_date - datetime.today()).days
        if days_left < 0:
            return f"Late by {-days_left} days"
        return f"{days_left} days left"

# -------------------------------
# CLASS: LoanManager
# -------------------------------
class LoanManager:
    def __init__(self):
        self.students = {}  # {sid: [StudentBookLoan, ...]}
        self.returned_books = []  # log of returned books

    def add_loan(self, loan):
        if loan.sid not in self.students:
            self.students[loan.sid] = []
        self.students[loan.sid].append(loan)

    def get_all_loans(self):
        all_loans = []
        for loans in self.students.values():
            all_loans.extend(loans)
        return all_loans

    def return_book(self, loan):
        loan.returned = True
        loan.return_date = datetime.today()
        self.returned_books.append(loan)

# -------------------------------
# GUI
# -------------------------------
class LoanSystemGUI:
    def __init__(self, root):
        self.manager = LoanManager()
        self.root = root
        self.root.title("Student Loan Management System")
        self.root.geometry("1050x650")
        self.root.config(bg="#f0f0f0")

        # Books dictionary
        self.books = {1: "Python Basics", 2: "Java Programming", 3: "Networking Fundamentals",
                      4: "Cybersecurity Essentials", 5: "Data Structures,6: Algorithms", 7: "Database Management"}

        # List to hold multiple books temporarily before saving
        self.temp_books = []

        # ------------------- TABS -------------------
        self.tab_control = ttk.Notebook(root)
        self.tab1 = ttk.Frame(self.tab_control)  # Active Loans
        self.tab2 = ttk.Frame(self.tab_control)  # Returned Books
        self.tab_control.add(self.tab1, text='Active Loans')
        self.tab_control.add(self.tab2, text='Returned Books')
        self.tab_control.pack(expand=1, fill='both')

        self.create_active_tab()
        self.create_returned_tab()

    # ------------------- ACTIVE LOANS TAB -------------------
    def create_active_tab(self):
        frame = tk.Frame(self.tab1, bg="#f0f0f0")
        frame.pack(pady=10, padx=10, anchor="w")

        # Student ID
        tk.Label(frame, text="Student ID:", font=("Arial", 11, "bold"), bg="#f0f0f0").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.sid_entry = tk.Entry(frame, font=("Arial", 11))
        self.sid_entry.grid(row=0, column=1, padx=5, pady=5)

        # Student Name
        tk.Label(frame, text="Student Name:", font=("Arial", 11, "bold"), bg="#f0f0f0").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.name_entry = tk.Entry(frame, font=("Arial", 11))
        self.name_entry.grid(row=1, column=1, padx=5, pady=5)

        # Book ID
        tk.Label(frame, text="Book ID:", font=("Arial", 11, "bold"), bg="#f0f0f0").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.book_entry = tk.Entry(frame, font=("Arial", 11))
        self.book_entry.grid(row=2, column=1, padx=5, pady=5)

        # Check Book Button
        tk.Button(frame, text="Check Book", command=self.show_book_name, bg="#FFC107", fg="black", font=("Arial", 10, "bold")).grid(row=2, column=2, padx=5)
        self.book_name_label = tk.Label(frame, text="", font=("Arial", 11, "italic"), bg="#f0f0f0", fg="green")
        self.book_name_label.grid(row=2, column=3, padx=5)

        # Loan Days
        tk.Label(frame, text="Loan Days (1-30):", font=("Arial", 11, "bold"), bg="#f0f0f0").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.days_entry = tk.Entry(frame, font=("Arial", 11))
        self.days_entry.grid(row=3, column=1, padx=5, pady=5)

        # Add More Book Button
        tk.Button(frame, text="Add More Book", command=self.add_temp_book, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).grid(row=4, column=0, columnspan=2, pady=10)

        # Save All Books Button
        tk.Button(frame, text="Save All Books", command=self.save_books, bg="#2196F3", fg="white", font=("Arial", 10, "bold")).grid(row=4, column=2, columnspan=2, pady=10)

        # ------------------- Temporary Book List -------------------
        tk.Label(frame, text="Temporary Books to Save:", font=("Arial", 11, "bold"), bg="#f0f0f0").grid(row=5, column=0, columnspan=2, pady=5, sticky="w")
        self.temp_listbox = tk.Listbox(frame, width=75, height=5)
        self.temp_listbox.grid(row=6, column=0, columnspan=3, padx=5, pady=5, sticky="w")

        # Remove selected temporary book
        tk.Button(frame, text="Remove Selected Book", command=self.remove_temp_book, bg="#F44336", fg="white", font=("Arial", 10, "bold")).grid(row=6, column=3, padx=5, pady=5)

        # ------------------- Active Loans Table -------------------
        table_frame = tk.Frame(self.tab1)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(table_frame)
        scrollbar.pack(side="right", fill="y")

        self.tree = ttk.Treeview(table_frame, columns=("SID", "Name", "Book", "Loan Date", "Due Date", "Status", "Action"),
                                 show="headings", yscrollcommand=scrollbar.set, height=15)
        scrollbar.config(command=self.tree.yview)

        self.tree.heading("SID", text="Student ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Book", text="Book Name")
        self.tree.heading("Loan Date", text="Loan Date")
        self.tree.heading("Due Date", text="Due Date")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Action", text="Action")

        self.tree.column("SID", width=70, anchor="center")
        self.tree.column("Name", width=120, anchor="w")
        self.tree.column("Book", width=200, anchor="w")
        self.tree.column("Loan Date", width=100, anchor="center")
        self.tree.column("Due Date", width=100, anchor="center")
        self.tree.column("Status", width=120, anchor="center")
        self.tree.column("Action", width=100, anchor="center")

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<ButtonRelease-1>", self.tree_action)

    # ------------------- RETURNED BOOKS TAB -------------------
    def create_returned_tab(self):
        table_frame = tk.Frame(self.tab2)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        scrollbar = ttk.Scrollbar(table_frame)
        scrollbar.pack(side="right", fill="y")

        self.returned_tree = ttk.Treeview(table_frame, columns=("SID", "Name", "Book", "Loan Date", "Due Date", "Return Date"),
                                          show="headings", yscrollcommand=scrollbar.set, height=20)
        scrollbar.config(command=self.returned_tree.yview)

        self.returned_tree.heading("SID", text="Student ID")
        self.returned_tree.heading("Name", text="Name")
        self.returned_tree.heading("Book", text="Book Name")
        self.returned_tree.heading("Loan Date", text="Loan Date")
        self.returned_tree.heading("Due Date", text="Due Date")
        self.returned_tree.heading("Return Date", text="Return Date")

        self.returned_tree.column("SID", width=70, anchor="center")
        self.returned_tree.column("Name", width=120, anchor="w")
        self.returned_tree.column("Book", width=200, anchor="w")
        self.returned_tree.column("Loan Date", width=100, anchor="center")
        self.returned_tree.column("Due Date", width=100, anchor="center")
        self.returned_tree.column("Return Date", width=120, anchor="center")

        self.returned_tree.pack(fill="both", expand=True)

    # ------------------- Helper Methods -------------------
    def show_book_name(self):
        book_id = self.book_entry.get()
        if not book_id.isdigit() or int(book_id) not in self.books:
            self.book_name_label.config(text="Invalid Book ID", fg="red")
        else:
            self.book_name_label.config(text=self.books[int(book_id)], fg="green")

    def add_temp_book(self):
        sid = self.sid_entry.get()
        name = self.name_entry.get()
        book_id = self.book_entry.get()
        days = self.days_entry.get()

        if not sid.isdigit() or int(sid) < 1:
            messagebox.showerror("Error", "Student ID must be a number starting from 1")
            return
        if not name.strip():
            messagebox.showerror("Error", "Student Name cannot be empty")
            return
        if not book_id.isdigit() or int(book_id) not in self.books:
            messagebox.showerror("Error", "Book ID is invalid")
            return
        if not days.isdigit() or not (1 <= int(days) <= 30):
            messagebox.showerror("Error", "Loan days must be between 1 and 30")
            return

        entry = (int(sid), name.strip(), int(book_id), self.books[int(book_id)], int(days))
        self.temp_books.append(entry)
        self.refresh_temp_listbox()
        self.clear_entries(book_only=True)

    def refresh_temp_listbox(self):
        self.temp_listbox.delete(0, tk.END)
        for sid, name, book_id, book_name, days in self.temp_books:
            self.temp_listbox.insert(tk.END, f"SID:{sid}, Name:{name}, Book:{book_name}, Days:{days}")

    def remove_temp_book(self):
        selected = self.temp_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a book to remove")
            return
        index = selected[0]
        removed = self.temp_books.pop(index)
        self.refresh_temp_listbox()
        messagebox.showinfo("Removed", f"Removed {removed[3]} from temporary list")

    def save_books(self):
        if not self.temp_books:
            messagebox.showwarning("Warning", "No books to save!")
            return
        for sid, name, book_id, book_name, days in self.temp_books:
            loan = StudentBookLoan(sid, name, book_id, book_name, days)
            self.manager.add_loan(loan)
        self.temp_books.clear()
        self.refresh_temp_listbox()
        self.show_loans()
        messagebox.showinfo("Success", "All books saved successfully!")

    def clear_entries(self, book_only=False):
        if not book_only:
            self.sid_entry.delete(0, tk.END)
            self.name_entry.delete(0, tk.END)
        self.book_entry.delete(0, tk.END)
        self.days_entry.delete(0, tk.END)
        self.book_name_label.config(text="")

    def show_loans(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for loan in self.manager.get_all_loans():
            if not loan.returned:
                self.tree.insert("", tk.END, values=(
                    loan.sid,
                    loan.name,
                    loan.book_name,
                    loan.loan_date.strftime("%Y-%m-%d"),
                    loan.due_date.strftime("%Y-%m-%d"),
                    loan.get_status(),
                    "Return"
                ))
        self.show_returned_books()

    def show_returned_books(self):
        for i in self.returned_tree.get_children():
            self.returned_tree.delete(i)
        for loan in self.manager.returned_books:
            self.returned_tree.insert("", tk.END, values=(
                loan.sid,
                loan.name,
                loan.book_name,
                loan.loan_date.strftime("%Y-%m-%d"),
                loan.due_date.strftime("%Y-%m-%d"),
                loan.return_date.strftime("%Y-%m-%d")
            ))

    def tree_action(self, event):
        selected_item = self.tree.focus()
        if not selected_item:
            return
        col = self.tree.identify_column(event.x)
        if col == "#7":  # Action column
            values = self.tree.item(selected_item, "values")
            sid = int(values[0])
            book_name = values[2]
            for loan in self.manager.students[sid]:
                if loan.book_name == book_name and not loan.returned:
                    self.manager.return_book(loan)
                    break
            self.show_loans()

# ------------------- RUN GUI -------------------
root = tk.Tk()
app = LoanSystemGUI(root)
root.mainloop()
