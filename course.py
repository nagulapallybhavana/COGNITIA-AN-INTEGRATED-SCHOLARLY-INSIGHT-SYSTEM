from tkinter import *
from tkinter import ttk, messagebox
import sqlite3

class Course:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Course Details")
        self.root.geometry("800x500+300+100")
        self.root.config(bg="white")

        # Variables
        self.var_name = StringVar()
        self.var_duration = StringVar()
        self.var_charges = StringVar()
        self.var_description = StringVar()
        self.selected_id = None

        # UI
        title = Label(self.root, text="Manage Course Details", font=("times new roman", 20, "bold"), bg="#033046", fg="white")
        title.pack(side=TOP, fill=X)

        # Form Frame
        frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        frame.place(x=10, y=50, width=780, height=150)

        # Labels and entries
        Label(frame, text="Course Name", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=10)
        Entry(frame, textvariable=self.var_name, font=("times new roman", 15), bg="lightyellow").place(x=150, y=10, width=200)

        Label(frame, text="Duration", font=("times new roman", 15, "bold"), bg="white").place(x=400, y=10)
        Entry(frame, textvariable=self.var_duration, font=("times new roman", 15), bg="lightyellow").place(x=500, y=10, width=200)

        Label(frame, text="Charges", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=60)
        Entry(frame, textvariable=self.var_charges, font=("times new roman", 15), bg="lightyellow").place(x=150, y=60, width=200)

        Label(frame, text="Description", font=("times new roman", 15, "bold"), bg="white").place(x=400, y=60)
        Entry(frame, textvariable=self.var_description, font=("times new roman", 15), bg="lightyellow").place(x=500, y=60, width=200)

        # Buttons
        btn_frame = Frame(frame, bg="white")
        btn_frame.place(x=10, y=100, width=750, height=40)

        Button(btn_frame, text="Add", command=self.add, font=("times new roman", 12, "bold"), bg="#2196f3", fg="white").pack(side=LEFT, padx=5)
        Button(btn_frame, text="Update", command=self.update, font=("times new roman", 12, "bold"), bg="#4caf50", fg="white").pack(side=LEFT, padx=5)
        Button(btn_frame, text="Delete", command=self.delete, font=("times new roman", 12, "bold"), bg="#f44336", fg="white").pack(side=LEFT, padx=5)
        Button(btn_frame, text="Clear", command=self.clear, font=("times new roman", 12, "bold"), bg="#607d8b", fg="white").pack(side=LEFT, padx=5)

        # Table Frame
        table_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=10, y=220, width=780, height=250)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)

        self.CourseTable = ttk.Treeview(table_frame, columns=("cid", "name", "duration", "charges", "description"),
                                        xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.CourseTable.xview)
        scroll_y.config(command=self.CourseTable.yview)

        for col in ("cid","name","duration","charges","description"):
            self.CourseTable.heading(col, text=col.capitalize())
            self.CourseTable.column(col, width=150)
        self.CourseTable["show"] = "headings"
        self.CourseTable.pack(fill=BOTH, expand=1)
        self.CourseTable.bind("<ButtonRelease-1>", self.get_data)

        self.create_table()
        self.show()

    # ----------------- Database Setup ----------------- #
    def create_table(self):
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        cur.execute("""CREATE TABLE IF NOT EXISTS course (
                        cid INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT UNIQUE,
                        duration TEXT,
                        charges TEXT,
                        description TEXT
                    )""")
        con.commit()
        con.close()

    # ----------------- Database Methods ----------------- #
    def add(self):
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            if self.var_name.get() == "":
                messagebox.showerror("Error", "Course name required")
                return
            cur.execute("INSERT INTO course (name,duration,charges,description) VALUES (?,?,?,?)",
                        (self.var_name.get(), self.var_duration.get(), self.var_charges.get(), self.var_description.get()))
            con.commit()
            messagebox.showinfo("Success", "Course added successfully")
            self.show()
        except Exception as ex:
            messagebox.showerror("Error", str(ex))
        finally:
            con.close()

    def show(self):
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM course")
            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert("", END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", str(ex))
        finally:
            con.close()

    def get_data(self, ev):
        f = self.CourseTable.focus()
        content = self.CourseTable.item(f)
        row = content['values']
        if row:
            self.var_name.set(row[1])
            self.var_duration.set(row[2])
            self.var_charges.set(row[3])
            self.var_description.set(row[4])
            self.selected_id = row[0]

    def update(self):
        if not self.selected_id:
            messagebox.showerror("Error", "Please select a course to update")
            return
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            cur.execute("UPDATE course SET name=?, duration=?, charges=?, description=? WHERE cid=?",
                        (self.var_name.get(), self.var_duration.get(), self.var_charges.get(), self.var_description.get(), self.selected_id))
            con.commit()
            messagebox.showinfo("Success", "Course updated successfully")
            self.show()
        except Exception as ex:
            messagebox.showerror("Error", str(ex))
        finally:
            con.close()

    def delete(self):
        if not self.selected_id:
            messagebox.showerror("Error", "Please select a course to delete")
            return
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            cur.execute("DELETE FROM course WHERE cid=?", (self.selected_id,))
            con.commit()
            messagebox.showinfo("Success", "Course deleted successfully")
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error", str(ex))
        finally:
            con.close()

    def clear(self):
        self.var_name.set("")
        self.var_duration.set("")
        self.var_charges.set("")
        self.var_description.set("")
        self.selected_id = None

# ----------------- Main ----------------- #
if __name__ == "__main__":
    root = Tk()
    obj = Course(root)
    root.mainloop()
