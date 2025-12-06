# import sqlite3
# from tkinter import *
# from tkinter import messagebox

# DB_PATH = "srms.db"  # Fixed database name

# class ViewResult:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Student Result Management System")
#         self.root.geometry("900x300")
#         self.root.config(bg="white")

#         self.var_search = StringVar()

#         Label(self.root, text="View Student Results", font=("goudy old style", 22, "bold"),
#               bg="orange", fg="black").pack(side=TOP, fill=X)

#         Label(self.root, text="Search By Roll No.", font=("goudy old style", 16), bg="white").place(x=50, y=70)

#         Entry(self.root, textvariable=self.var_search, font=("goudy old style", 16),
#               bg="lightyellow").place(x=250, y=70, width=200, height=30)

#         Button(self.root, text="Search", font=("goudy old style", 15), bg="deepskyblue", fg="white",
#                command=self.search_result).place(x=470, y=70, width=100, height=30)

#         Button(self.root, text="Clear", font=("goudy old style", 15), bg="gray", fg="white",
#                command=self.clear_result).place(x=580, y=70, width=100, height=30)

#         headers = ["Roll No", "Name", "Course", "Marks Obtained", "Total Marks", "Percentage"]
#         self.labels = []

#         for i, header in enumerate(headers):
#             lbl = Label(self.root, text=header, font=("goudy old style", 14, "bold"),
#                         bg="lightgray", relief="solid", bd=1, padx=5, pady=5)
#             lbl.place(x=50 + i*130, y=130, width=130, height=30)

#         for i in range(len(headers)):
#             lbl = Label(self.root, text="", font=("goudy old style", 14),
#                         bg="white", relief="solid", bd=1, padx=5, pady=5)
#             lbl.place(x=50 + i*130, y=160, width=130, height=30)
#             self.labels.append(lbl)

#     def search_result(self):
#         roll = self.var_search.get().strip()
#         if not roll:
#             messagebox.showerror("Error", "Please enter a Roll Number")
#             return

#         try:
#             con = sqlite3.connect(DB_PATH)
#             cur = con.cursor()

#             # Fetch student info from 'student' table
#             cur.execute("SELECT roll, name, course FROM student WHERE roll=?", (roll,))
#             student = cur.fetchone()

#             if student:
#                 self.labels[0].config(text=student[0])
#                 self.labels[1].config(text=student[1])
#                 self.labels[2].config(text=student[2])

#                 # Fetch result info from 'result' table
#                 cur.execute("SELECT marks, total, percent FROM result WHERE roll=?", (roll,))
#                 result = cur.fetchone()

#                 if result:
#                     self.labels[3].config(text=result[0])
#                     self.labels[4].config(text=result[1])
#                     self.labels[5].config(text=result[2])
#                 else:
#                     self.labels[3].config(text="N/A")
#                     self.labels[4].config(text="N/A")
#                     self.labels[5].config(text="N/A")
#             else:
#                 messagebox.showerror("Error", "Roll Number not found!")
#                 self.clear_result()

#             con.close()
#         except Exception as e:
#             messagebox.showerror("Database Error", str(e))

#     def clear_result(self):
#         self.var_search.set("")
#         for lbl in self.labels:
#             lbl.config(text="")

# if __name__ == "__main__":
#     root = Tk()
#     app = ViewResult(root)
#     root.mainloop()


import sqlite3
from tkinter import *
from tkinter import messagebox

DB_PATH = "srms.db"  # Must match result.py

class ViewResult:
    def __init__(self, root):
        self.root = root
        self.root.title("COGNITIA : An Integrated Scholarly Insight System")
        self.root.geometry("900x300")
        self.root.config(bg="white")

        self.var_search = StringVar()

        Label(self.root, text="View Student Results", font=("goudy old style", 22, "bold"),
              bg="orange", fg="black").pack(side=TOP, fill=X)

        Label(self.root, text="Search By Roll No.", font=("goudy old style", 16), bg="white").place(x=50, y=70)

        Entry(self.root, textvariable=self.var_search, font=("goudy old style", 16),
              bg="lightyellow").place(x=250, y=70, width=200, height=30)

        Button(self.root, text="Search", font=("goudy old style", 15), bg="deepskyblue", fg="white",
               command=self.search_result).place(x=470, y=70, width=100, height=30)

        Button(self.root, text="Clear", font=("goudy old style", 15), bg="gray", fg="white",
               command=self.clear_result).place(x=580, y=70, width=100, height=30)

        headers = ["Roll No", "Name", "Course", "Marks Obtained", "Full Marks", "Percentage"]
        self.labels = []

        for i, header in enumerate(headers):
            lbl = Label(self.root, text=header, font=("goudy old style", 14, "bold"),
                        bg="lightgray", relief="solid", bd=1, padx=5, pady=5)
            lbl.place(x=50 + i*130, y=130, width=130, height=30)

        for i in range(len(headers)):
            lbl = Label(self.root, text="", font=("goudy old style", 14),
                        bg="white", relief="solid", bd=1, padx=5, pady=5)
            lbl.place(x=50 + i*130, y=160, width=130, height=30)
            self.labels.append(lbl)

    def search_result(self):
        roll = self.var_search.get().strip()
        if not roll:
            messagebox.showerror("Error", "Please enter a Roll Number")
            return

        try:
            con = sqlite3.connect(DB_PATH)
            cur = con.cursor()

            # Fetch student info
            cur.execute("SELECT roll, name, course FROM student WHERE roll=?", (roll,))
            student = cur.fetchone()

            if student:
                self.labels[0].config(text=student[0])
                self.labels[1].config(text=student[1])
                self.labels[2].config(text=student[2])

                # Fetch result info
                cur.execute("SELECT marks_obtained, full_marks, per FROM result WHERE roll=?", (roll,))
                result = cur.fetchone()

                if result:
                    self.labels[3].config(text=result[0])
                    self.labels[4].config(text=result[1])
                    self.labels[5].config(text=result[2] + " %")
                else:
                    self.labels[3].config(text="N/A")
                    self.labels[4].config(text="N/A")
                    self.labels[5].config(text="N/A")
            else:
                messagebox.showerror("Error", "Roll Number not found!")
                self.clear_result()

            con.close()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def clear_result(self):
        self.var_search.set("")
        for lbl in self.labels:
            lbl.config(text="")

if __name__ == "__main__":
    root = Tk()
    app = ViewResult(root)
    root.mainloop()
