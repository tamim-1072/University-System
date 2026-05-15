import tkinter as tk
from tkinter import ttk
import sqlite3


# ==================================================
# DATABASE RESET
# ==================================================
def init_db():
    conn = sqlite3.connect("university.db")
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS tbl_student")
    cur.execute("DROP TABLE IF EXISTS tbl_unit")
    cur.execute("DROP TABLE IF EXISTS tbl_timetable")

    cur.execute("""
    CREATE TABLE tbl_student (
        studentId TEXT PRIMARY KEY,
        st_name TEXT,
        st_city TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE tbl_unit (
        unitNo TEXT PRIMARY KEY,
        un_name TEXT,
        un_credit INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE tbl_timetable (
        studentId TEXT,
        unitNo TEXT,
        tm_slot TEXT
    )
    """)

    conn.commit()
    conn.close()


# ==================================================
# APP
# ==================================================
class UniversityApp:

    def __init__(self, root):
        self.root = root
        self.root.title("University System")
        self.root.geometry("1200x750")

        # ================= PROFESSIONAL STYLE =================
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.root.configure(bg="#eef2f7")

        self.style.configure("TFrame", background="#eef2f7")
        self.style.configure("TLabelframe", background="#eef2f7")
        self.style.configure("TLabelframe.Label",
                             font=("Arial", 10, "bold"),
                             foreground="#2c3e50")

        self.style.configure("TButton",
                             background="#2c3e50",
                             foreground="white",
                             padding=6)

        self.style.map("TButton",
                       background=[("active", "#34495e")])

        # ======================================================

        self.nb = ttk.Notebook(root)
        self.nb.pack(fill="both", expand=True)

        self.f1 = ttk.Frame(self.nb)
        self.f2 = ttk.Frame(self.nb)
        self.f3 = ttk.Frame(self.nb)

        self.nb.add(self.f1, text="Students")
        self.nb.add(self.f2, text="Units")
        self.nb.add(self.f3, text="Timetable")

        self.setup_student()
        self.setup_unit()
        self.setup_timetable()

        self.refresh_all()

    # ==================================================
    def refresh_all(self):
        self.refresh_students()
        self.refresh_units()
        self.refresh_timetable()
        self.refresh_dropdowns()

    # ==================================================
    # STUDENT
    # ==================================================
    def setup_student(self):
        form = ttk.LabelFrame(self.f1, text="Students")
        form.pack(fill="x", padx=10, pady=10)

        self.s_id = ttk.Entry(form)
        self.s_id.grid(row=0, column=1, padx=5)

        self.s_name = ttk.Entry(form)
        self.s_name.grid(row=0, column=3, padx=5)

        self.s_city = ttk.Entry(form)
        self.s_city.grid(row=0, column=5, padx=5)

        ttk.Label(form, text="ID").grid(row=0, column=0)
        ttk.Label(form, text="Name").grid(row=0, column=2)
        ttk.Label(form, text="City").grid(row=0, column=4)

        ttk.Button(form, text="ADD",
                   command=self.add_student).grid(row=0, column=6)

        ttk.Button(form, text="UPDATE",
                   command=self.update_student).grid(row=0, column=7)

        ttk.Button(form, text="DELETE",
                   command=self.delete_student).grid(row=0, column=8)

        self.s_tree = ttk.Treeview(
            self.f1,
            columns=("studentId", "st_name", "st_city"),
            show="headings"
        )

        for c in ("studentId", "st_name", "st_city"):
            self.s_tree.heading(c, text=c)

        self.s_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def add_student(self):
        conn = sqlite3.connect("university.db")

        conn.execute(
            "INSERT INTO tbl_student VALUES (?,?,?)",
            (self.s_id.get(), self.s_name.get(), self.s_city.get())
        )

        conn.commit()
        conn.close()

        self.refresh_all()

    def update_student(self):
        conn = sqlite3.connect("university.db")

        conn.execute("""
            UPDATE tbl_student
            SET st_name=?, st_city=?
            WHERE studentId=?
        """, (self.s_name.get(),
              self.s_city.get(),
              self.s_id.get()))

        conn.commit()
        conn.close()

        self.refresh_all()

    def delete_student(self):
        conn = sqlite3.connect("university.db")

        conn.execute(
            "DELETE FROM tbl_student WHERE studentId=?",
            (self.s_id.get(),)
        )

        conn.commit()
        conn.close()

        self.refresh_all()

    def refresh_students(self):
        for i in self.s_tree.get_children():
            self.s_tree.delete(i)

        conn = sqlite3.connect("university.db")

        for r in conn.execute("SELECT * FROM tbl_student"):
            self.s_tree.insert("", "end", values=r)

        conn.close()

    # ==================================================
    # UNIT
    # ==================================================
    def setup_unit(self):
        form = ttk.LabelFrame(self.f2, text="Units")
        form.pack(fill="x", padx=10, pady=10)

        self.u_no = ttk.Entry(form)
        self.u_no.grid(row=0, column=1, padx=5)

        self.u_name = ttk.Entry(form)
        self.u_name.grid(row=0, column=3, padx=5)

        self.u_credit = ttk.Entry(form)
        self.u_credit.grid(row=0, column=5, padx=5)

        ttk.Label(form, text="Unit No").grid(row=0, column=0)
        ttk.Label(form, text="Name").grid(row=0, column=2)
        ttk.Label(form, text="Credit").grid(row=0, column=4)

        ttk.Button(form, text="ADD",
                   command=self.add_unit).grid(row=0, column=6)

        ttk.Button(form, text="UPDATE",
                   command=self.update_unit).grid(row=0, column=7)

        ttk.Button(form, text="DELETE",
                   command=self.delete_unit).grid(row=0, column=8)

        self.u_tree = ttk.Treeview(
            self.f2,
            columns=("unitNo", "un_name", "un_credit"),
            show="headings"
        )

        for c in ("unitNo", "un_name", "un_credit"):
            self.u_tree.heading(c, text=c)

        self.u_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def add_unit(self):
        conn = sqlite3.connect("university.db")

        conn.execute(
            "INSERT INTO tbl_unit VALUES (?,?,?)",
            (self.u_no.get(),
             self.u_name.get(),
             self.u_credit.get())
        )

        conn.commit()
        conn.close()

        self.refresh_all()

    def update_unit(self):
        conn = sqlite3.connect("university.db")

        conn.execute("""
            UPDATE tbl_unit
            SET un_name=?, un_credit=?
            WHERE unitNo=?
        """, (self.u_name.get(),
              self.u_credit.get(),
              self.u_no.get()))

        conn.commit()
        conn.close()

        self.refresh_all()

    def delete_unit(self):
        conn = sqlite3.connect("university.db")

        conn.execute(
            "DELETE FROM tbl_unit WHERE unitNo=?",
            (self.u_no.get(),)
        )

        conn.commit()
        conn.close()

        self.refresh_all()

    def refresh_units(self):
        for i in self.u_tree.get_children():
            self.u_tree.delete(i)

        conn = sqlite3.connect("university.db")

        for r in conn.execute("SELECT * FROM tbl_unit"):
            self.u_tree.insert("", "end", values=r)

        conn.close()

    # ==================================================
    # TIMETABLE
    # ==================================================
    def setup_timetable(self):
        form = ttk.LabelFrame(self.f3, text="Timetable")
        form.pack(fill="x", padx=10, pady=10)

        self.t_student = ttk.Combobox(form, state="readonly")
        self.t_student.grid(row=0, column=1)

        self.t_unit = ttk.Combobox(form, state="readonly")
        self.t_unit.grid(row=0, column=3)

        self.t_time = ttk.Entry(form)
        self.t_time.grid(row=0, column=5)

        ttk.Label(form, text="Student").grid(row=0, column=0)
        ttk.Label(form, text="Unit No").grid(row=0, column=2)
        ttk.Label(form, text="Time").grid(row=0, column=4)

        ttk.Button(form, text="ADD",
                   command=self.add_timetable).grid(row=0, column=6)

        ttk.Button(form, text="DELETE",
                   command=self.delete_timetable).grid(row=0, column=7)

        self.t_tree = ttk.Treeview(
            self.f3,
            columns=("studentId", "unitNo", "tm_slot"),
            show="headings"
        )

        for c in ("studentId", "unitNo", "tm_slot"):
            self.t_tree.heading(c, text=c)

        self.t_tree.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_dropdowns(self):
        conn = sqlite3.connect("university.db")

        self.t_student["values"] = [
            r[0] for r in conn.execute(
                "SELECT studentId FROM tbl_student")
        ]

        self.t_unit["values"] = [
            r[0] for r in conn.execute(
                "SELECT unitNo FROM tbl_unit")
        ]

        conn.close()

    def add_timetable(self):
        conn = sqlite3.connect("university.db")

        conn.execute(
            "INSERT INTO tbl_timetable VALUES (?,?,?)",
            (self.t_student.get(),
             self.t_unit.get(),
             self.t_time.get())
        )

        conn.commit()
        conn.close()

        self.refresh_all()

    def delete_timetable(self):
        conn = sqlite3.connect("university.db")

        conn.execute("""
            DELETE FROM tbl_timetable
            WHERE studentId=? AND unitNo=?
        """, (self.t_student.get(),
              self.t_unit.get()))

        conn.commit()
        conn.close()

        self.refresh_all()

    def refresh_timetable(self):
        for i in self.t_tree.get_children():
            self.t_tree.delete(i)

        conn = sqlite3.connect("university.db")

        for r in conn.execute("SELECT * FROM tbl_timetable"):
            self.t_tree.insert("", "end", values=r)

        conn.close()


# ==================================================
# RUN
# ==================================================
if __name__ == "__main__":
    init_db()

    root = tk.Tk()

    app = UniversityApp(root)

    root.mainloop()