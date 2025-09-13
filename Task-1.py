# Student Grades Manager Application
# This application allows users to add, display, search, and analyze student records stored in a CSV file.
# The GUI is built using Tkinter.

import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# --- csv file path ---
CSV_FILE = "students.csv"

# --- Main Application Class ---
class App(tk.Tk):
    def __init__(self):
        # --- Initialize the main window ---
        super().__init__()
        self.title("Student Grades Manager")
        self.geometry("700x600")

        # --- Input Frame ---
        self.frame = ttk.Frame(self, padding=12)
        self.frame.pack(fill="x", padx=10, pady=6)

        # --- Title ---
        ttk.Label(self.frame, text="Add a Student Record", font=("Helvetica", 14)).grid(row=0, column=0, columnspan=2, pady=5)

        # --- Student ID ---
        ttk.Label(self.frame, text="Student ID").grid(row=1, column=0, sticky='w', pady=5)
        self.std_id = tk.StringVar()
        ttk.Entry(self.frame, textvariable=self.std_id).grid(row=1, column=1, sticky='ew', pady=5)

        # --- Name ---
        ttk.Label(self.frame, text="Name").grid(row=2, column=0, sticky='w', pady=5)
        self.name_var = tk.StringVar()
        ttk.Entry(self.frame, textvariable=self.name_var).grid(row=2, column=1, sticky='ew', pady=5)

        # --- Math Marks ---
        ttk.Label(self.frame, text="Math Marks").grid(row=3, column=0, sticky='w', pady=5)
        self.math_marks = tk.StringVar()
        ttk.Entry(self.frame, textvariable=self.math_marks).grid(row=3, column=1, sticky='ew', pady=5)

        # --- English Marks ---
        ttk.Label(self.frame, text="English Marks").grid(row=4, column=0, sticky='w', pady=5)
        self.eng_marks = tk.StringVar()
        ttk.Entry(self.frame, textvariable=self.eng_marks).grid(row=4, column=1, sticky='ew', pady=5)

        # --- Science Marks ---
        ttk.Label(self.frame, text="Science Marks").grid(row=5, column=0, sticky='w', pady=5)
        self.sci_marks = tk.StringVar()
        ttk.Entry(self.frame, textvariable=self.sci_marks).grid(row=5, column=1, sticky='ew', pady=5)

        # --- Buttons ---
        ttk.Button(self.frame, text="Add Student", command=self.submit).grid(row=6, column=0, columnspan=2, pady=8)
        ttk.Button(self.frame, text="Display Records", command=self.display_records).grid(row=7, column=0, columnspan=2, pady=8)
        ttk.Button(self.frame, text="Show Statistics", command=self.show_statistics).grid(row=8, column=0, columnspan=2, pady=8)

        # --- Search Frame ---
        self.search_frame = ttk.LabelFrame(self, text="Search Record", padding=10)
        self.search_frame.pack(fill="x", padx=10, pady=10)

        # --- Search Widgets ---
        ttk.Label(self.search_frame, text="Search by ID or Name:").grid(row=0, column=0, padx=5, pady=5)
        self.search_var = tk.StringVar()
        ttk.Entry(self.search_frame, textvariable=self.search_var).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(self.search_frame, text="Search", command=self.search_record).grid(row=0, column=2, padx=5, pady=5)

        # --- Treeview ---
        self.tree_frame = ttk.Frame(self)
        self.tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # --- Treeview for displaying records ---
        self.tree = ttk.Treeview(self.tree_frame, columns=("ID", "Name", "Math", "English", "Science"), show="headings")
        for col in ("ID", "Name", "Math", "English", "Science"):
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor='center', width=100)
        self.tree.pack(fill="both", expand=True, side="left")

        # vertical scrollbar for tree
        vsb = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=vsb.set)
        vsb.pack(side="right", fill="y")

        # Load data on startup (if file exists)
        self.load_data()

    # --- Submit the form --- Save to CSV ---
    def submit(self):
        s_id = self.std_id.get().strip()
        name = self.name_var.get().strip()
        math = self.math_marks.get().strip()
        english = self.eng_marks.get().strip()
        science = self.sci_marks.get().strip()

        # --- Validation ---
        if not (s_id and name and math and english and science):
            messagebox.showwarning("Validation", "All fields are required!")
            return
        if not (s_id.isdigit() and math.isdigit() and english.isdigit() and science.isdigit()):
            messagebox.showwarning("Validation", "ID and marks must be numbers!")
            return

        # --- Check for duplicate ID ---
        if os.path.isfile(CSV_FILE):
            with open(CSV_FILE, "r", newline="") as f:
                reader = csv.reader(f)
                hdr = next(reader, None)  # skip header if present
                for row in reader:
                    if row and row[0] == s_id:
                        messagebox.showwarning("Duplicate ID", f"Student ID {s_id} already exists!")
                        return

        # --- Save directly to CSV ---
        file_exists = os.path.isfile(CSV_FILE)
        with open(CSV_FILE, "a", newline="") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["ID", "Name", "Math", "English", "Science"])
            writer.writerow([s_id, name, math, english, science])

        # --- Clear inputs ---
        self.std_id.set("")
        self.name_var.set("")
        self.math_marks.set("")
        self.eng_marks.set("")
        self.sci_marks.set("")

        messagebox.showinfo("Submitted", f"Record for {name} Saved !!!")

        # (optional) update table immediately:
        self.tree.insert("", "end", values=(s_id, name, math, english, science))

    # --- Display updated records ---
    def display_records(self):
        # Clear existing rows then load from CSV
        self.tree.delete(*self.tree.get_children())
        self.load_data()

    def load_data(self):
        """Load CSV into tree. Skip header row if present."""
        # Clear current tree
        self.tree.delete(*self.tree.get_children())

        if not os.path.isfile(CSV_FILE):
            return

        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.reader(file)
            headers = next(reader, None)  # header or first row
            for row in reader:
                if not row:
                    continue
                # insert only rows with expected columns
                if len(row) >= 5:
                    self.tree.insert("", "end", values=(row[0], row[1], row[2], row[3], row[4]))

    # --- Search for a record ---
    def search_record(self):
        search_text = self.search_var.get().strip().lower()
        if not search_text:
            messagebox.showwarning("Search Error", "Enter ID or Name to search!")
            return

        # Clear current treeview
        self.tree.delete(*self.tree.get_children())
        if not os.path.isfile(CSV_FILE):
            messagebox.showwarning("No Data", "No records found!")
            return

        # Search in CSV and populate treeview
        found = False
        with open(CSV_FILE, "r", newline="") as f:
            reader = csv.reader(f)
            headers = next(reader, None)
            for row in reader:
                if not row:
                    continue
                sid = row[0].lower()
                name = row[1].lower() if len(row) > 1 else ""
                if search_text in sid or search_text in name:
                    if len(row) >= 5:
                        self.tree.insert("", "end", values=row)
                        found = True
        if not found:
            messagebox.showinfo("Not Found", "No matching records found!")

    # --- Show statistics ---
    def show_statistics(self):
        if not os.path.isfile(CSV_FILE):
            messagebox.showwarning("No Data", "No records found!")
            return

        math_marks, english_marks, science_marks = [], [], []

        with open(CSV_FILE, "r", newline="") as f:
            reader = csv.reader(f)
            headers = next(reader, None)
            for row in reader:
                if len(row) < 5:
                    continue
                try:
                    math_marks.append(int(row[2]))
                    english_marks.append(int(row[3]))
                    science_marks.append(int(row[4]))
                except ValueError:
                    # skip rows with invalid numbers
                    continue

        if not math_marks:
            messagebox.showinfo("Statistics", "No valid data to show statistics.")
            return

        def stats(arr):
            return (sum(arr) / len(arr), max(arr), min(arr))

        m_avg, m_max, m_min = stats(math_marks)
        e_avg, e_max, e_min = stats(english_marks)
        s_avg, s_max, s_min = stats(science_marks)

        stats_text = (
            f"Math: Avg={m_avg:.2f}, High={m_max}, Low={m_min}\n"
            f"English: Avg={e_avg:.2f}, High={e_max}, Low={e_min}\n"
            f"Science: Avg={s_avg:.2f}, High={s_max}, Low={s_min}"
        )

        messagebox.showinfo("Statistics", stats_text)


# --- Run the application ---
if __name__ == "__main__":
    App().mainloop()
