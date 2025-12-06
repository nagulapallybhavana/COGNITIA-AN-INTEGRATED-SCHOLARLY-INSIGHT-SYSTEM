# from tkinter import *
# from tkinter import ttk, messagebox
# import sqlite3

# class Student:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Manage Student Details")
#         self.root.geometry("1250x550+100+50")
#         self.root.config(bg="white")
                                          
#         self.create_table()

#         title = Label(self.root, text="Manage Student Details", font=("times new roman", 20, "bold"), bg="#033054", fg="white")
#         title.pack(side=TOP, fill=X)

#         # === Variables ===
#         self.var_roll = StringVar()
#         self.var_name = StringVar()
#         self.var_email = StringVar()
#         self.var_gender = StringVar()
#         self.var_dob = StringVar()
#         self.var_contact = StringVar()
#         self.var_course = StringVar()
#         self.var_a_date = StringVar()
#         self.var_state = StringVar()
#         self.var_city = StringVar()
#         self.var_pin = StringVar()

#         # === Frame ===
#         frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
#         frame.place(x=10, y=60, width=900, height=470)

#         # === Left Side Entries ===
#         Label(frame, text="Roll No.", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=10)
#         Entry(frame, textvariable=self.var_roll, font=("times new roman", 15), bg="lightyellow").place(x=150, y=10, width=200)

#         Label(frame, text="D.O.B(dd-mm-yyyy)", font=("times new roman", 15, "bold"), bg="white").place(x=400, y=10)
#         Entry(frame, textvariable=self.var_dob, font=("times new roman", 15), bg="lightyellow").place(x=600, y=10, width=200)

#         Label(frame, text="Name", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=50)
#         Entry(frame, textvariable=self.var_name, font=("times new roman", 15), bg="lightyellow").place(x=150, y=50, width=200)

#         Label(frame, text="Contact No.", font=("times new roman", 15, "bold"), bg="white").place(x=400, y=50)
#         Entry(frame, textvariable=self.var_contact, font=("times new roman", 15), bg="lightyellow").place(x=600, y=50, width=200)

#         Label(frame, text="Email", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=90)
#         Entry(frame, textvariable=self.var_email, font=("times new roman", 15), bg="lightyellow").place(x=150, y=90, width=200)

#         Label(frame, text="Select Course", font=("times new roman", 15, "bold"), bg="white").place(x=400, y=90)
#         Entry(frame, textvariable=self.var_course, font=("times new roman", 15), bg="lightyellow").place(x=600, y=90, width=200)

#         Label(frame, text="Gender", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=130)
#         gender_combo = ttk.Combobox(frame, textvariable=self.var_gender, font=("times new roman", 15), state='readonly')
#         gender_combo['values'] = ("Male", "Female", "Other")
#         gender_combo.place(x=150, y=130, width=200)
#         gender_combo.current(0)

#         Label(frame, text="Admission Date", font=("times new roman", 15, "bold"), bg="white").place(x=400, y=130)
#         Entry(frame, textvariable=self.var_a_date, font=("times new roman", 15), bg="lightyellow").place(x=600, y=130, width=200)

#         Label(frame, text="State", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=170)
#         Entry(frame, textvariable=self.var_state, font=("times new roman", 15), bg="lightyellow").place(x=150, y=170, width=200)

#         Label(frame, text="City", font=("times new roman", 15, "bold"), bg="white").place(x=400, y=170)
#         Entry(frame, textvariable=self.var_city, font=("times new roman", 15), bg="lightyellow").place(x=600, y=170, width=200)

#         Label(frame, text="Pin Code", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=210)
#         Entry(frame, textvariable=self.var_pin, font=("times new roman", 15), bg="lightyellow").place(x=150, y=210, width=200)

#         Label(frame, text="Address", font=("times new roman", 15, "bold"), bg="white").place(x=10, y=250)
#         self.txt_address = Text(frame, font=("times new roman", 15), bg="lightyellow")
#         self.txt_address.place(x=150, y=250, width=650, height=80)

#         # === Buttons ===
#         Button(frame, text="Save", font=("times new roman", 15, "bold"), bg="#2196f3", fg="white", command=self.save).place(x=150, y=350, width=100)
#         Button(frame, text="Update", font=("times new roman", 15, "bold"), bg="#4caf50", fg="white", command=self.update).place(x=270, y=350, width=100)
#         Button(frame, text="Delete", font=("times new roman", 15, "bold"), bg="#f44336", fg="white", command=self.delete).place(x=390, y=350, width=100)
#         Button(frame, text="Clear", font=("times new roman", 15, "bold"), bg="#607d8b", fg="white", command=self.clear).place(x=510, y=350, width=100)

#         # === Right Frame (Search + Table) ===
#         right_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
#         right_frame.place(x=920, y=60, width=320, height=470)

#         Label(right_frame, text="Search (Roll/Name/Email)", font=("times new roman", 13, "bold"), bg="white").place(x=10, y=10)
#         self.search_txt = Entry(right_frame, font=("times new roman", 14), bg="lightyellow")
#         self.search_txt.place(x=10, y=40, width=200)
#         Button(right_frame, text="Search", font=("times new roman", 14), bg="#03a9f4", fg="white", command=self.search).place(x=220, y=38, width=80)

#         self.StudentTable = ttk.Treeview(
#             right_frame,
#             columns=("roll", "name", "email", "gender", "dob", "contact", "course", "a_date", "state", "city", "pin", "address"),
#             show='headings'
#         )

#         for col in ("roll", "name", "email", "gender", "dob", "contact", "course", "a_date", "state", "city", "pin", "address"):
#             self.StudentTable.heading(col, text=col.capitalize().replace("_", " "))
#             self.StudentTable.column(col, width=100, anchor=CENTER)

#         self.StudentTable.place(x=0, y=80, width=315, height=370)

#         scroll_x = Scrollbar(right_frame, orient=HORIZONTAL, command=self.StudentTable.xview)
#         self.StudentTable.configure(xscrollcommand=scroll_x.set)
#         scroll_x.pack(side=BOTTOM, fill=X)

#         self.fetch()

#     def create_table(self):
#         con = sqlite3.connect(database="rms.db")
#         cur = con.cursor()
#         cur.execute('''
#             CREATE TABLE IF NOT EXISTS student (
#                 roll TEXT PRIMARY KEY,
#                 name TEXT,
#                 email TEXT,
#                 gender TEXT,
#                 dob TEXT,
#                 contact TEXT,
#                 course TEXT,
#                 a_date TEXT,
#                 state TEXT,
#                 city TEXT,
#                 pin TEXT,
#                 address TEXT
#             )
#         ''')
#         con.commit()
#         con.close()

#     def save(self):
#         con = sqlite3.connect(database="rms.db")
#         cur = con.cursor()
#         try:
#             if self.var_roll.get() == "":
#                 messagebox.showerror("Error", "Roll No. is required")
#                 return
            
#             # Debug prints for saved data
#             print("Saving student:", self.var_roll.get(), self.var_name.get(), self.var_email.get(), self.var_gender.get(), self.var_dob.get(),
#                   self.var_contact.get(), self.var_course.get(), self.var_a_date.get(), self.var_state.get(),
#                   self.var_city.get(), self.var_pin.get(), self.txt_address.get("1.0", END).strip())

#             cur.execute("INSERT INTO student VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (
#                 self.var_roll.get(), self.var_name.get(), self.var_email.get(), self.var_gender.get(), self.var_dob.get(),
#                 self.var_contact.get(), self.var_course.get(), self.var_a_date.get(), self.var_state.get(),
#                 self.var_city.get(), self.var_pin.get(), self.txt_address.get("1.0", END).strip()
#             ))
#             con.commit()
#             messagebox.showinfo("Success", "Student added successfully")
#             self.fetch()
#         except sqlite3.IntegrityError:
#             messagebox.showerror("Error", "Roll No. already exists")
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error: {str(ex)}")
#         finally:
#             con.close()

#     def fetch(self):
#         con = sqlite3.connect(database="rms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT * FROM student")
#             rows = cur.fetchall()
#             self.StudentTable.delete(*self.StudentTable.get_children())
#             for row in rows:
#                 self.StudentTable.insert('', END, values=row)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error: {str(ex)}")
#         finally:
#             con.close()

#     def clear(self):
#         self.var_roll.set("")
#         self.var_name.set("")
#         self.var_email.set("")
#         self.var_gender.set("Male")
#         self.var_dob.set("")
#         self.var_contact.set("")
#         self.var_course.set("")
#         self.var_a_date.set("")
#         self.var_state.set("")
#         self.var_city.set("")
#         self.var_pin.set("")
#         self.txt_address.delete("1.0", END)

#     def update(self):
#         con = sqlite3.connect(database="rms.db")
#         cur = con.cursor()
#         try:
#             if self.var_roll.get() == "":
#                 messagebox.showerror("Error", "Roll No. is required")
#                 return

#             cur.execute("""
#                 UPDATE student SET
#                     name=?,
#                     email=?,
#                     gender=?,
#                     dob=?,
#                     contact=?,
#                     course=?,
#                     a_date=?,
#                     state=?,
#                     city=?,
#                     pin=?,
#                     address=?
#                 WHERE roll=?
#             """, (
#                 self.var_name.get(), self.var_email.get(), self.var_gender.get(), self.var_dob.get(),
#                 self.var_contact.get(), self.var_course.get(), self.var_a_date.get(), self.var_state.get(),
#                 self.var_city.get(), self.var_pin.get(), self.txt_address.get("1.0", END).strip(),
#                 self.var_roll.get()
#             ))
#             con.commit()
#             messagebox.showinfo("Success", "Student updated successfully")
#             self.fetch()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error: {str(ex)}")
#         finally:
#             con.close()

#     def delete(self):
#         con = sqlite3.connect(database="rms.db")
#         cur = con.cursor()
#         try:
#             if self.var_roll.get() == "":
#                 messagebox.showerror("Error", "Roll No. is required")
#                 return

#             cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
#             con.commit()
#             messagebox.showinfo("Success", "Student deleted successfully")
#             self.fetch()
#             self.clear()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error: {str(ex)}")
#         finally:
#             con.close()

#     def search(self):
#         con = sqlite3.connect(database="rms.db")
#         cur = con.cursor()
#         try:
#             key = self.search_txt.get()
#             if key == "":
#                 messagebox.showerror("Error", "Please enter search keyword")
#                 return
#             sql = """
#                 SELECT * FROM student WHERE 
#                 roll LIKE ? OR
#                 name LIKE ? OR
#                 email LIKE ?
#             """
#             key_wild = f'%{key}%'
#             cur.execute(sql, (key_wild, key_wild, key_wild))
#             rows = cur.fetchall()
#             self.StudentTable.delete(*self.StudentTable.get_children())
#             for row in rows:
#                 self.StudentTable.insert('', END, values=row)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error: {str(ex)}")
#         finally:
#             con.close()


# if __name__ == "__main__":
#     root = Tk()
#     obj = Student(root)
#     root.mainloop()













































# from tkinter import *
# from tkinter import ttk, messagebox
# from tkcalendar import DateEntry
# import sqlite3

# class Student:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Manage Student Details")
#         self.root.geometry("1250x600+80+120")
#         self.root.config(bg="white")
#         self.root.focus_force()

#         # Variables
#         self.var_roll = StringVar()
#         self.var_name = StringVar()
#         self.var_email = StringVar()
#         self.var_gender = StringVar()
#         self.var_dob = StringVar()
#         self.var_contact = StringVar()
#         self.var_admission = StringVar()
#         self.var_course = StringVar()
#         self.var_state = StringVar()
#         self.var_city = StringVar()
#         self.var_pincode = StringVar()

#         # Create table (student only)
#         self.create_table()

#         # Title
#         title = Label(self.root, text="Manage Student Details", font=("goudy old style", 20, "bold"),
#                       bg="#0f4d7d", fg="white").place(x=10, y=15, relwidth=1, height=35)

#         # Labels & Entry fields
#         lbl_roll = Label(self.root, text="Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=60)
#         txt_roll = Entry(self.root, textvariable=self.var_roll, font=("goudy old style", 15),
#                          bg="lightyellow").place(x=150, y=60, width=200)

#         lbl_name = Label(self.root, text="Name", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=100)
#         txt_name = Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15),
#                          bg="lightyellow").place(x=150, y=100, width=200)

#         lbl_email = Label(self.root, text="Email", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=140)
#         txt_email = Entry(self.root, textvariable=self.var_email, font=("goudy old style", 15),
#                           bg="lightyellow").place(x=150, y=140, width=200)

#         lbl_gender = Label(self.root, text="Gender", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=180)
#         cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender,
#                                   values=("Male", "Female", "Other"), font=("goudy old style", 15),
#                                   state='readonly', justify=CENTER)
#         cmb_gender.place(x=150, y=180, width=200)
#         cmb_gender.current(0)

#         # --- DOB with Calendar ---
#         lbl_dob = Label(self.root, text="D.O.B", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=220)
#         txt_dob = DateEntry(self.root, textvariable=self.var_dob, font=("goudy old style", 15),
#                             background='darkblue', foreground='white', date_pattern='dd-mm-yyyy')
#         txt_dob.place(x=150, y=220, width=200)

#         lbl_contact = Label(self.root, text="Contact", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=260)
#         txt_contact = Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15),
#                             bg="lightyellow").place(x=150, y=260, width=200)

#         # --- Admission Date with Calendar ---
#         lbl_admission = Label(self.root, text="Admission Date", font=("goudy old style", 15, "bold"),
#                               bg="white").place(x=10, y=300)
#         txt_admission = DateEntry(self.root, textvariable=self.var_admission, font=("goudy old style", 15),
#                                   background='darkblue', foreground='white', date_pattern='dd-mm-yyyy')
#         txt_admission.place(x=150, y=300, width=200)

#         lbl_course = Label(self.root, text="Course", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=340)
#         self.course_combo = ttk.Combobox(self.root, textvariable=self.var_course, font=("goudy old style", 15),
#                                          state='readonly', justify=CENTER)
#         self.course_combo.place(x=150, y=340, width=200)
#         self.fetch_courses()

#         # --- State Dropdown (29 states of India) ---
#         lbl_state = Label(self.root, text="State", font=("goudy old style", 15, "bold"), bg="white").place(x=400, y=60)
#         states_of_india = [
#             "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
#             "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand",
#             "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur",
#             "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab",
#             "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
#             "Uttar Pradesh", "Uttarakhand", "West Bengal", "Jammu and Kashmir"
#         ]
#         cmb_state = ttk.Combobox(self.root, textvariable=self.var_state, values=states_of_india,
#                                  font=("goudy old style", 15), state='readonly', justify=CENTER)
#         cmb_state.place(x=550, y=60, width=200)
#         cmb_state.current(0)

#         lbl_city = Label(self.root, text="City", font=("goudy old style", 15, "bold"), bg="white").place(x=400, y=100)
#         txt_city = Entry(self.root, textvariable=self.var_city, font=("goudy old style", 15),
#                          bg="lightyellow").place(x=550, y=100, width=200)

#         lbl_pincode = Label(self.root, text="Pincode", font=("goudy old style", 15, "bold"),
#                             bg="white").place(x=400, y=140)
#         txt_pincode = Entry(self.root, textvariable=self.var_pincode, font=("goudy old style", 15),
#                             bg="lightyellow").place(x=550, y=140, width=200)

#         lbl_address = Label(self.root, text="Address", font=("goudy old style", 15, "bold"), bg="white").place(x=400, y=180)
#         self.txt_address = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
#         self.txt_address.place(x=550, y=180, width=300, height=80)

#         # Buttons
#         self.btn_add = Button(self.root, text="Save", font=("goudy old style", 15, "bold"),
#                               bg="#2196f3", fg="white", command=self.add)
#         self.btn_add.place(x=550, y=280, width=100, height=35)

#         self.btn_update = Button(self.root, text="Update", font=("goudy old style", 15, "bold"),
#                                  bg="#4caf50", fg="white", command=self.update)
#         self.btn_update.place(x=660, y=280, width=100, height=35)

#         self.btn_delete = Button(self.root, text="Delete", font=("goudy old style", 15, "bold"),
#                                  bg="#f44336", fg="white", command=self.delete)
#         self.btn_delete.place(x=770, y=280, width=100, height=35)

#         self.btn_clear = Button(self.root, text="Clear", font=("goudy old style", 15, "bold"),
#                                 bg="#607d8b", fg="white", command=self.clear)
#         self.btn_clear.place(x=880, y=280, width=100, height=35)

#         # Search frame
#         lbl_search = Label(self.root, text="Search by Roll No", font=("goudy old style", 15, "bold"),
#                            bg="white").place(x=400, y=340)
#         self.var_search = StringVar()
#         txt_search = Entry(self.root, textvariable=self.var_search, font=("goudy old style", 15),
#                            bg="lightyellow").place(x=600, y=340, width=180)
#         btn_search = Button(self.root, text="Search", font=("goudy old style", 15, "bold"),
#                             bg="#0f4d7d", fg="white", command=self.search)
#         btn_search.place(x=800, y=340, width=100, height=30)

#         # Student Details Table
#         self.frame_table = Frame(self.root, bd=2, relief=RIDGE)
#         self.frame_table.place(x=0, y=380, relwidth=1, height=220)

#         scrolly = Scrollbar(self.frame_table, orient=VERTICAL)
#         scrollx = Scrollbar(self.frame_table, orient=HORIZONTAL)

#         self.student_table = ttk.Treeview(self.frame_table,
#                                           columns=("roll", "name", "email", "gender", "dob", "contact", "admission",
#                                                    "course", "state", "city", "pincode", "address"),
#                                           xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)

#         scrollx.pack(side=BOTTOM, fill=X)
#         scrolly.pack(side=RIGHT, fill=Y)
#         scrollx.config(command=self.student_table.xview)
#         scrolly.config(command=self.student_table.yview)

#         self.student_table.heading("roll", text="Roll No")
#         self.student_table.heading("name", text="Name")
#         self.student_table.heading("email", text="Email")
#         self.student_table.heading("gender", text="Gender")
#         self.student_table.heading("dob", text="D.O.B")
#         self.student_table.heading("contact", text="Contact")
#         self.student_table.heading("admission", text="Admission Date")
#         self.student_table.heading("course", text="Course")
#         self.student_table.heading("state", text="State")
#         self.student_table.heading("city", text="City")
#         self.student_table.heading("pincode", text="Pincode")
#         self.student_table.heading("address", text="Address")

#         self.student_table["show"] = "headings"

#         for col in self.student_table["columns"]:
#             self.student_table.column(col, width=100)

#         self.student_table.pack(fill=BOTH, expand=1)
#         self.student_table.bind("<ButtonRelease-1>", self.get_data)

#         self.show()

#     # ---------------- DB Functions ---------------- #
#     def create_table(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         cur.execute("""CREATE TABLE IF NOT EXISTS student(
#                         roll TEXT PRIMARY KEY,
#                         name TEXT,
#                         email TEXT,
#                         gender TEXT,
#                         dob TEXT,
#                         contact TEXT,
#                         admission TEXT,
#                         course TEXT,
#                         state TEXT,
#                         city TEXT,
#                         pincode TEXT,
#                         address TEXT
#                     )""")
#         con.commit()
#         con.close()

#     def fetch_courses(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT name FROM course")
#             rows = cur.fetchall()
#             course_list = [row[0] for row in rows]
#             self.course_combo['values'] = course_list
#             if course_list:
#                 self.course_combo.current(0)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error fetching courses: {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def add(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("INSERT INTO student(roll, name, email, gender, dob, contact, admission, course, state, city, pincode, address) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
#                         (self.var_roll.get(),
#                          self.var_name.get(),
#                          self.var_email.get(),
#                          self.var_gender.get(),
#                          self.var_dob.get(),
#                          self.var_contact.get(),
#                          self.var_admission.get(),
#                          self.var_course.get(),
#                          self.var_state.get(),
#                          self.var_city.get(),
#                          self.var_pincode.get(),
#                          self.txt_address.get("1.0", END)))
#             con.commit()
#             messagebox.showinfo("Success", "Student Added Successfully", parent=self.root)
#             self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def show(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT * FROM student")
#             rows = cur.fetchall()
#             self.student_table.delete(*self.student_table.get_children())
#             for row in rows:
#                 self.student_table.insert('', END, values=row)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def get_data(self, ev):
#         f = self.student_table.focus()
#         content = self.student_table.item(f)
#         row = content["values"]
#         if row:
#             self.var_roll.set(row[0])
#             self.var_name.set(row[1])
#             self.var_email.set(row[2])
#             self.var_gender.set(row[3])
#             self.var_dob.set(row[4])
#             self.var_contact.set(row[5])
#             self.var_admission.set(row[6])
#             self.var_course.set(row[7])
#             self.var_state.set(row[8])
#             self.var_city.set(row[9])
#             self.var_pincode.set(row[10])
#             self.txt_address.delete("1.0", END)
#             self.txt_address.insert(END, row[11])

#     def update(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("UPDATE student SET name=?, email=?, gender=?, dob=?, contact=?, admission=?, course=?, state=?, city=?, pincode=?, address=? WHERE roll=?",
#                         (self.var_name.get(),
#                          self.var_email.get(),
#                          self.var_gender.get(),
#                          self.var_dob.get(),
#                          self.var_contact.get(),
#                          self.var_admission.get(),
#                          self.var_course.get(),
#                          self.var_state.get(),
#                          self.var_city.get(),
#                          self.var_pincode.get(),
#                          self.txt_address.get("1.0", END),
#                          self.var_roll.get()))
#             con.commit()
#             messagebox.showinfo("Success", "Student Updated Successfully", parent=self.root)
#             self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def delete(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
#             con.commit()
#             messagebox.showinfo("Success", "Student Deleted Successfully", parent=self.root)
#             self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def clear(self):
#         self.var_roll.set("")
#         self.var_name.set("")
#         self.var_email.set("")
#         self.var_gender.set("Male")
#         self.var_dob.set("")
#         self.var_contact.set("")
#         self.var_admission.set("")
#         self.var_course.set("")
#         self.var_state.set("")
#         self.var_city.set("")
#         self.var_pincode.set("")
#         self.txt_address.delete("1.0", END)

#     def search(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT * FROM student WHERE roll=?", (self.var_search.get(),))
#             row = cur.fetchone()
#             self.student_table.delete(*self.student_table.get_children())
#             if row:
#                 self.student_table.insert('', END, values=row)
#             else:
#                 messagebox.showerror("Error", "No record found", parent=self.root)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()


# if __name__ == "__main__":
#     root = Tk()
#     obj = Student(root)
#     root.mainloop()


























# from tkinter import *
# from tkinter import ttk, messagebox
# import sqlite3
# import re  # for email validation

# class Student:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Student Management System")
#         self.root.geometry("1170x700+0+0")
#         self.root.config(bg="white")

#         # === Variables ===
#         self.var_roll = StringVar()
#         self.var_name = StringVar()
#         self.var_email = StringVar()
#         self.var_gender = StringVar()
#         self.var_dob = StringVar()
#         self.var_contact = StringVar()
#         self.var_admission = StringVar()
#         self.var_course = StringVar()
#         self.var_state = StringVar()
#         self.var_city = StringVar()
#         self.var_pincode = StringVar()

#         title = Label(self.root, text="Manage Student Details", font=("goudy old style", 20, "bold"),
#                       bg="#033054", fg="white")
#         title.place(x=0, y=0, relwidth=1, height=50)

#         # === Widgets ===
#         lbl_roll = Label(self.root, text="Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=80)
#         txt_roll = Entry(self.root, textvariable=self.var_roll, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=80, width=200)

#         lbl_name = Label(self.root, text="Name", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=120)
#         txt_name = Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=120, width=200)

#         lbl_email = Label(self.root, text="Email", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=160)
#         txt_email = Entry(self.root, textvariable=self.var_email, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=160, width=200)

#         lbl_gender = Label(self.root, text="Gender", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=200)
#         cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender, values=("Select", "Male", "Female", "Other"),
#                                   font=("goudy old style", 15), state='readonly', justify=CENTER)
#         cmb_gender.place(x=200, y=200, width=200)
#         cmb_gender.current(0)

#         lbl_dob = Label(self.root, text="D.O.B", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=240)
#         txt_dob = Entry(self.root, textvariable=self.var_dob, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=240, width=200)

#         lbl_contact = Label(self.root, text="Contact No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=280)
#         txt_contact = Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=280, width=200)

#         lbl_admission = Label(self.root, text="Admission Date", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=320)
#         txt_admission = Entry(self.root, textvariable=self.var_admission, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=320, width=200)

#         lbl_course = Label(self.root, text="Course", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=80)
#         self.course_list = self.fetch_course()
#         cmb_course = ttk.Combobox(self.root, textvariable=self.var_course, values=self.course_list,
#                                   font=("goudy old style", 15), state='readonly', justify=CENTER)
#         cmb_course.place(x=600, y=80, width=200)
#         if self.course_list:
#             cmb_course.current(0)

#         lbl_state = Label(self.root, text="State", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=120)
#         txt_state = Entry(self.root, textvariable=self.var_state, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=120, width=200)

#         lbl_city = Label(self.root, text="City", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=160)
#         txt_city = Entry(self.root, textvariable=self.var_city, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=160, width=200)

#         lbl_pincode = Label(self.root, text="Pincode", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=200)
#         txt_pincode = Entry(self.root, textvariable=self.var_pincode, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=200, width=200)

#         lbl_address = Label(self.root, text="Address", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=240)
#         self.txt_address = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
#         self.txt_address.place(x=600, y=240, width=300, height=100)

#         # === Buttons ===
#         btn_add = Button(self.root, text="Save", command=self.add, font=("goudy old style", 15, "bold"), bg="#2196f3", fg="white").place(x=950, y=80, width=120, height=35)
#         btn_update = Button(self.root, text="Update", command=self.update, font=("goudy old style", 15, "bold"), bg="#4caf50", fg="white").place(x=950, y=130, width=120, height=35)
#         btn_delete = Button(self.root, text="Delete", command=self.delete, font=("goudy old style", 15, "bold"), bg="#f44336", fg="white").place(x=950, y=180, width=120, height=35)
#         btn_clear = Button(self.root, text="Clear", command=self.clear, font=("goudy old style", 15, "bold"), bg="#607d8b", fg="white").place(x=950, y=230, width=120, height=35)

#         # === Search ===
#         lbl_search = Label(self.root, text="Search By Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=380)
#         self.var_search = StringVar()
#         txt_search = Entry(self.root, textvariable=self.var_search, font=("goudy old style", 15), bg="lightyellow").place(x=250, y=380, width=200)
#         btn_search = Button(self.root, text="Search", command=self.search, font=("goudy old style", 15, "bold"), bg="#4caf50", fg="white").place(x=480, y=380, width=120, height=35)

#         # === Table ===
#         self.course_frame = Frame(self.root, bd=2, relief=RIDGE)
#         self.course_frame.place(x=0, y=430, relwidth=1, height=270)

#         scroll_x = Scrollbar(self.course_frame, orient=HORIZONTAL)
#         scroll_y = Scrollbar(self.course_frame, orient=VERTICAL)
#         self.StudentTable = ttk.Treeview(self.course_frame, columns=("roll", "name", "email", "gender", "dob", "contact", "admission", "course", "state", "city", "pincode", "address"),
#                                          xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
#         scroll_x.pack(side=BOTTOM, fill=X)
#         scroll_y.pack(side=RIGHT, fill=Y)
#         scroll_x.config(command=self.StudentTable.xview)
#         scroll_y.config(command=self.StudentTable.yview)

#         for col in self.StudentTable["columns"]:
#             self.StudentTable.heading(col, text=col.capitalize())
#             self.StudentTable.column(col, width=100)
#         self.StudentTable["show"] = "headings"
#         self.StudentTable.pack(fill=BOTH, expand=1)
#         self.StudentTable.bind("<ButtonRelease-1>", self.get_data)
#         self.show()

#     # ===== Fetch courses =====
#     def fetch_course(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT name FROM course")
#             rows = cur.fetchall()
#             return [row[0] for row in rows]
#         except:
#             return []
#         finally:
#             con.close()

#     # ===== Validation function =====
#     def validate_inputs(self):
#         # Email validation
#         email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
#         if not re.match(email_pattern, self.var_email.get()):
#             messagebox.showerror("Error", "Please enter a valid email address", parent=self.root)
#             return False

#         # Contact validation
#         if not (self.var_contact.get().isdigit() and len(self.var_contact.get()) == 10):
#             messagebox.showerror("Error", "Please enter a valid 10-digit contact number", parent=self.root)
#             return False

#         return True

#     # ===== Add student =====
#     def add(self):
#         if not self.validate_inputs():
#             return
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("INSERT INTO student(roll, name, email, gender, dob, contact, admission, course, state, city, pincode, address) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
#                         (self.var_roll.get(), self.var_name.get(), self.var_email.get(), self.var_gender.get(), self.var_dob.get(),
#                          self.var_contact.get(), self.var_admission.get(), self.var_course.get(), self.var_state.get(),
#                          self.var_city.get(), self.var_pincode.get(), self.txt_address.get("1.0", END)))
#             con.commit()
#             messagebox.showinfo("Success", "Student Added Successfully", parent=self.root)
#             self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     # ===== Update student =====
#     def update(self):
#         if not self.validate_inputs():
#             return
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("UPDATE student SET name=?, email=?, gender=?, dob=?, contact=?, admission=?, course=?, state=?, city=?, pincode=?, address=? WHERE roll=?",
#                         (self.var_name.get(), self.var_email.get(), self.var_gender.get(), self.var_dob.get(), self.var_contact.get(),
#                          self.var_admission.get(), self.var_course.get(), self.var_state.get(), self.var_city.get(),
#                          self.var_pincode.get(), self.txt_address.get("1.0", END), self.var_roll.get()))
#             con.commit()
#             messagebox.showinfo("Success", "Student Updated Successfully", parent=self.root)
#             self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     # ===== Delete student =====
#     def delete(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
#             con.commit()
#             messagebox.showinfo("Success", "Student Deleted Successfully", parent=self.root)
#             self.show()
#             self.clear()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     # ===== Show data =====
#     def show(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT * FROM student")
#             rows = cur.fetchall()
#             self.StudentTable.delete(*self.StudentTable.get_children())
#             for row in rows:
#                 self.StudentTable.insert('', END, values=row)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     # ===== Search =====
#     def search(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT * FROM student WHERE roll=?", (self.var_search.get(),))
#             row = cur.fetchone()
#             self.StudentTable.delete(*self.StudentTable.get_children())
#             if row:
#                 self.StudentTable.insert('', END, values=row)
#             else:
#                 messagebox.showinfo("Info", "No Record Found", parent=self.root)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     # ===== Get data from table =====
#     def get_data(self, ev):
#         f = self.StudentTable.focus()
#         content = self.StudentTable.item(f)
#         row = content['values']
#         if row:
#             self.var_roll.set(row[0])
#             self.var_name.set(row[1])
#             self.var_email.set(row[2])
#             self.var_gender.set(row[3])
#             self.var_dob.set(row[4])
#             self.var_contact.set(row[5])
#             self.var_admission.set(row[6])
#             self.var_course.set(row[7])
#             self.var_state.set(row[8])
#             self.var_city.set(row[9])
#             self.var_pincode.set(row[10])
#             self.txt_address.delete("1.0", END)
#             self.txt_address.insert(END, row[11])

#     # ===== Clear fields =====
#     def clear(self):
#         self.var_roll.set("")
#         self.var_name.set("")
#         self.var_email.set("")
#         self.var_gender.set("Select")
#         self.var_dob.set("")
#         self.var_contact.set("")
#         self.var_admission.set("")
#         self.var_course.set("")
#         self.var_state.set("")
#         self.var_city.set("")
#         self.var_pincode.set("")
#         self.txt_address.delete("1.0", END)

# if __name__ == "__main__":
#     root = Tk()
#     obj = Student(root)
#     root.mainloop()
















# from tkinter import *
# from tkinter import ttk, messagebox
# import sqlite3
# import re  # for email validation

# class Student:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Student Management System")
#         self.root.geometry("1170x700+0+0")
#         self.root.config(bg="white")

#         # === Variables ===
#         self.var_roll = StringVar()
#         self.var_name = StringVar()
#         self.var_email = StringVar()
#         self.var_gender = StringVar()
#         self.var_dob = StringVar()
#         self.var_contact = StringVar()
#         self.var_admission = StringVar()
#         self.var_course = StringVar()
#         self.var_state = StringVar()
#         self.var_city = StringVar()
#         self.var_pincode = StringVar()
#         self.var_search = StringVar()

#         # === Title ===
#         title = Label(self.root, text="Manage Student Details", font=("goudy old style", 20, "bold"),
#                       bg="#033054", fg="white")
#         title.place(x=0, y=0, relwidth=1, height=50)

#         # === Widgets ===
#         Label(self.root, text="Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=80)
#         Entry(self.root, textvariable=self.var_roll, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=80, width=200)

#         Label(self.root, text="Name", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=120)
#         Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=120, width=200)

#         Label(self.root, text="Email", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=160)
#         Entry(self.root, textvariable=self.var_email, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=160, width=200)

#         Label(self.root, text="Gender", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=200)
#         self.cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender,
#                                        values=("Select", "Male", "Female", "Other"), font=("goudy old style", 15),
#                                        state='readonly', justify=CENTER)
#         self.cmb_gender.place(x=200, y=200, width=200)
#         self.cmb_gender.current(0)

#         Label(self.root, text="D.O.B", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=240)
#         Entry(self.root, textvariable=self.var_dob, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=240, width=200)

#         Label(self.root, text="Contact No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=280)
#         Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=280, width=200)

#         Label(self.root, text="Admission Date", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=320)
#         Entry(self.root, textvariable=self.var_admission, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=320, width=200)

#         Label(self.root, text="Course", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=80)
#         self.course_list = self.fetch_course()
#         self.cmb_course = ttk.Combobox(self.root, textvariable=self.var_course, values=self.course_list,
#                                        font=("goudy old style", 15), state='readonly', justify=CENTER)
#         self.cmb_course.place(x=600, y=80, width=200)
#         if self.course_list: self.cmb_course.current(0)

#         Label(self.root, text="State", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=120)
#         Entry(self.root, textvariable=self.var_state, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=120, width=200)

#         Label(self.root, text="City", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=160)
#         Entry(self.root, textvariable=self.var_city, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=160, width=200)

#         Label(self.root, text="Pincode", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=200)
#         Entry(self.root, textvariable=self.var_pincode, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=200, width=200)

#         Label(self.root, text="Address", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=240)
#         self.txt_address = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
#         self.txt_address.place(x=600, y=240, width=300, height=100)

#         # === Buttons ===
#         Button(self.root, text="Save", command=self.add, font=("goudy old style", 15, "bold"),
#                bg="#2196f3", fg="white").place(x=950, y=80, width=120, height=35)
#         Button(self.root, text="Update", command=self.update, font=("goudy old style", 15, "bold"),
#                bg="#4caf50", fg="white").place(x=950, y=130, width=120, height=35)
#         Button(self.root, text="Delete", command=self.delete, font=("goudy old style", 15, "bold"),
#                bg="#f44336", fg="white").place(x=950, y=180, width=120, height=35)
#         Button(self.root, text="Clear", command=self.clear, font=("goudy old style", 15, "bold"),
#                bg="#607d8b", fg="white").place(x=950, y=230, width=120, height=35)

#         # === Search ===
#         Label(self.root, text="Search By Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=380)
#         Entry(self.root, textvariable=self.var_search, font=("goudy old style", 15), bg="lightyellow").place(x=250, y=380, width=200)
#         Button(self.root, text="Search", command=self.search, font=("goudy old style", 15, "bold"),
#                bg="#4caf50", fg="white").place(x=480, y=380, width=120, height=35)

#         # === Table ===
#         self.table_frame = Frame(self.root, bd=2, relief=RIDGE)
#         self.table_frame.place(x=0, y=430, relwidth=1, height=270)

#         scroll_x = Scrollbar(self.table_frame, orient=HORIZONTAL)
#         scroll_y = Scrollbar(self.table_frame, orient=VERTICAL)
#         self.StudentTable = ttk.Treeview(self.table_frame,
#                                          columns=("roll", "name", "email", "gender", "dob", "contact",
#                                                   "admission", "course", "state", "city", "pincode", "address"),
#                                          xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
#         scroll_x.pack(side=BOTTOM, fill=X)
#         scroll_y.pack(side=RIGHT, fill=Y)
#         scroll_x.config(command=self.StudentTable.xview)
#         scroll_y.config(command=self.StudentTable.yview)

#         for col in self.StudentTable["columns"]:
#             self.StudentTable.heading(col, text=col.capitalize())
#             self.StudentTable.column(col, width=100)
#         self.StudentTable["show"] = "headings"
#         self.StudentTable.pack(fill=BOTH, expand=1)
#         self.StudentTable.bind("<ButtonRelease-1>", self.get_data)

#         self.show()  # display data on start

#     # ===== Fetch courses =====
#     def fetch_course(self):
#         con = sqlite3.connect(database="srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT name FROM course")
#             rows = cur.fetchall()
#             return [row[0] for row in rows]
#         except:
#             return []
#         finally:
#             con.close()

#     # ===== Validation =====
#     def validate_inputs(self):
#         email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
#         if not re.match(email_pattern, self.var_email.get()):
#             messagebox.showerror("Error", "Please enter a valid email", parent=self.root)
#             return False
#         if not (self.var_contact.get().isdigit() and len(self.var_contact.get()) == 10):
#             messagebox.showerror("Error", "Please enter a valid 10-digit contact number", parent=self.root)
#             return False
#         return True

#     # ===== CRUD Operations =====
#     def add(self):
#         if not self.validate_inputs():
#             return
#         con = sqlite3.connect("srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("INSERT INTO student(roll,name,email,gender,dob,contact,admission,course,state,city,pincode,address) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
#                         (self.var_roll.get(), self.var_name.get(), self.var_email.get(), self.var_gender.get(),
#                          self.var_dob.get(), self.var_contact.get(), self.var_admission.get(), self.var_course.get(),
#                          self.var_state.get(), self.var_city.get(), self.var_pincode.get(), self.txt_address.get("1.0", END)))
#             con.commit()
#             messagebox.showinfo("Success", "Student added successfully", parent=self.root)
#             self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def update(self):
#         if not self.validate_inputs():
#             return
#         con = sqlite3.connect("srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute(
#                 "UPDATE student SET name=?,email=?,gender=?,dob=?,contact=?,admission=?,course=?,state=?,city=?,pincode=?,address=? WHERE roll=?",
#                 (self.var_name.get(), self.var_email.get(), self.var_gender.get(), self.var_dob.get(),
#                  self.var_contact.get(), self.var_admission.get(), self.var_course.get(), self.var_state.get(),
#                  self.var_city.get(), self.var_pincode.get(), self.txt_address.get("1.0", END), self.var_roll.get()))
#             con.commit()
#             messagebox.showinfo("Success", "Student updated successfully", parent=self.root)
#             self.show()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def delete(self):
#         con = sqlite3.connect("srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
#             con.commit()
#             messagebox.showinfo("Success", "Student deleted successfully", parent=self.root)
#             self.show()
#             self.clear()
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def show(self):
#         con = sqlite3.connect("srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT * FROM student")
#             rows = cur.fetchall()
#             self.StudentTable.delete(*self.StudentTable.get_children())
#             for row in rows:
#                 self.StudentTable.insert('', END, values=row)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def search(self):
#         con = sqlite3.connect("srms.db")
#         cur = con.cursor()
#         try:
#             cur.execute("SELECT * FROM student WHERE roll=?", (self.var_search.get(),))
#             row = cur.fetchone()
#             self.StudentTable.delete(*self.StudentTable.get_children())
#             if row:
#                 self.StudentTable.insert('', END, values=row)
#             else:
#                 messagebox.showinfo("Info", "No Record Found", parent=self.root)
#         except Exception as ex:
#             messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
#         finally:
#             con.close()

#     def get_data(self, ev):
#         f = self.StudentTable.focus()
#         content = self.StudentTable.item(f)
#         row = content['values']
#         if row:
#             self.var_roll.set(row[0])
#             self.var_name.set(row[1])
#             self.var_email.set(row[2])
#             self.var_gender.set(row[3])
#             self.var_dob.set(row[4])
#             self.var_contact.set(row[5])
#             self.var_admission.set(row[6])
#             self.var_course.set(row[7])
#             self.var_state.set(row[8])
#             self.var_city.set(row[9])
#             self.var_pincode.set(row[10])
#             self.txt_address.delete("1.0", END)
#             self.txt_address.insert(END, row[11])

#     def clear(self):
#         self.var_roll.set("")
#         self.var_name.set("")
#         self.var_email.set("")
#         self.var_gender.set("Select")
#         self.var_dob.set("")
#         self.var_contact.set("")
#         self.var_admission.set("")
#         self.var_course.set("")
#         self.var_state.set("")
#         self.var_city.set("")
#         self.var_pincode.set("")
#         self.txt_address.delete("1.0", END)


# if __name__ == "__main__":
#     root = Tk()
#     obj = Student(root)
#     root.mainloop()




from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
import re
from tkcalendar import DateEntry  # for date picker

class Student:
    def __init__(self, root):
        self.root = root
        self.root.title("COGNITIA : An Integrated Scholarly Insight System")
        self.root.geometry("1170x700+0+0")
        self.root.config(bg="white")

        # === Variables ===
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_email = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_contact = StringVar()
        self.var_admission = StringVar()
        self.var_course = StringVar()
        self.var_state = StringVar()
        self.var_city = StringVar()
        self.var_pincode = StringVar()
        self.var_search = StringVar()

        # === Title ===
        title = Label(self.root, text="Manage Student Details", font=("goudy old style", 20, "bold"),
                      bg="#033054", fg="white")
        title.place(x=0, y=0, relwidth=1, height=50)

        # === Widgets ===
        Label(self.root, text="Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=80)
        Entry(self.root, textvariable=self.var_roll, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=80, width=200)

        Label(self.root, text="Name", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=120)
        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=120, width=200)

        Label(self.root, text="Email", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=160)
        Entry(self.root, textvariable=self.var_email, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=160, width=200)

        Label(self.root, text="Gender", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=200)
        self.cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender,
                                       values=("Select", "Male", "Female", "Other"), font=("goudy old style", 15),
                                       state='readonly', justify=CENTER)
        self.cmb_gender.place(x=200, y=200, width=200)
        self.cmb_gender.current(0)

        Label(self.root, text="D.O.B", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=240)
        self.txt_dob = DateEntry(self.root, textvariable=self.var_dob, font=("goudy old style", 15),
                                 bg="lightyellow", date_pattern='yyyy-mm-dd')
        self.txt_dob.place(x=200, y=240, width=200)

        Label(self.root, text="Contact No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=280)
        Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=280, width=200)

        Label(self.root, text="Admission Date", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=320)
        self.txt_admission = DateEntry(self.root, textvariable=self.var_admission, font=("goudy old style", 15),
                                       bg="lightyellow", date_pattern='yyyy-mm-dd')
        self.txt_admission.place(x=200, y=320, width=200)

        Label(self.root, text="Course", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=80)
        self.course_list = self.fetch_course()
        self.cmb_course = ttk.Combobox(self.root, textvariable=self.var_course, values=self.course_list,
                                       font=("goudy old style", 15), state='readonly', justify=CENTER)
        self.cmb_course.place(x=600, y=80, width=200)
        if self.course_list: self.cmb_course.current(0)

        Label(self.root, text="State", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=120)
        states_list = ["Andhra Pradesh","Arunachal Pradesh","Assam","Bihar","Chhattisgarh","Goa","Gujarat","Haryana",
                       "Himachal Pradesh","Jharkhand","Karnataka","Kerala","Madhya Pradesh","Maharashtra","Manipur",
                       "Meghalaya","Mizoram","Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana",
                       "Tripura","Uttar Pradesh","Uttarakhand","West Bengal","Delhi"]
        self.cmb_state = ttk.Combobox(self.root, textvariable=self.var_state, values=states_list,
                                      font=("goudy old style", 15), state='readonly', justify=CENTER)
        self.cmb_state.place(x=600, y=120, width=200)
        self.cmb_state.current(0)

        Label(self.root, text="City", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=160)
        Entry(self.root, textvariable=self.var_city, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=160, width=200)

        Label(self.root, text="Pincode", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=200)
        Entry(self.root, textvariable=self.var_pincode, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=200, width=200)

        Label(self.root, text="Address", font=("goudy old style", 15, "bold"), bg="white").place(x=450, y=240)
        self.txt_address = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
        self.txt_address.place(x=600, y=240, width=300, height=100)

        # === Buttons ===
        Button(self.root, text="Save", command=self.add, font=("goudy old style", 15, "bold"),
               bg="#2196f3", fg="white").place(x=950, y=80, width=120, height=35)
        Button(self.root, text="Update", command=self.update, font=("goudy old style", 15, "bold"),
               bg="#4caf50", fg="white").place(x=950, y=130, width=120, height=35)
        Button(self.root, text="Delete", command=self.delete, font=("goudy old style", 15, "bold"),
               bg="#f44336", fg="white").place(x=950, y=180, width=120, height=35)
        Button(self.root, text="Clear", command=self.clear, font=("goudy old style", 15, "bold"),
               bg="#607d8b", fg="white").place(x=950, y=230, width=120, height=35)

        # === Search ===
        Label(self.root, text="Search By Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=50, y=380)
        Entry(self.root, textvariable=self.var_search, font=("goudy old style", 15), bg="lightyellow").place(x=250, y=380, width=200)
        Button(self.root, text="Search", command=self.search, font=("goudy old style", 15, "bold"),
               bg="#4caf50", fg="white").place(x=480, y=380, width=120, height=35)

        # === Table ===
        self.table_frame = Frame(self.root, bd=2, relief=RIDGE)
        self.table_frame.place(x=0, y=430, relwidth=1, height=270)

        scroll_x = Scrollbar(self.table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(self.table_frame, orient=VERTICAL)
        self.StudentTable = ttk.Treeview(self.table_frame,
                                         columns=("roll", "name", "email", "gender", "dob", "contact",
                                                  "admission", "course", "state", "city", "pincode", "address"),
                                         xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.StudentTable.xview)
        scroll_y.config(command=self.StudentTable.yview)

        for col in self.StudentTable["columns"]:
            self.StudentTable.heading(col, text=col.capitalize())
            self.StudentTable.column(col, width=100)
        self.StudentTable["show"] = "headings"
        self.StudentTable.pack(fill=BOTH, expand=1)
        self.StudentTable.bind("<ButtonRelease-1>", self.get_data)

        self.show()  # display data on start

    # ===== Fetch courses =====
    def fetch_course(self):
        con = sqlite3.connect(database="srms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT name FROM course")
            rows = cur.fetchall()
            return [row[0] for row in rows]
        except:
            return []
        finally:
            con.close()

    # ===== Validation =====
    def validate_inputs(self):
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, self.var_email.get()):
            messagebox.showerror("Error", "Please enter a valid email", parent=self.root)
            return False
        if not (self.var_contact.get().isdigit() and len(self.var_contact.get()) == 10):
            messagebox.showerror("Error", "Please enter a valid 10-digit contact number", parent=self.root)
            return False
        return True

    # ===== CRUD Operations =====
    def add(self):
        if not self.validate_inputs():
            return
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            cur.execute("INSERT INTO student(roll,name,email,gender,dob,contact,admission,course,state,city,pincode,address) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
                        (self.var_roll.get(), self.var_name.get(), self.var_email.get(), self.var_gender.get(),
                         self.var_dob.get(), self.var_contact.get(), self.var_admission.get(), self.var_course.get(),
                         self.var_state.get(), self.var_city.get(), self.var_pincode.get(), self.txt_address.get("1.0", END)))
            con.commit()
            messagebox.showinfo("Success", "Student added successfully", parent=self.root)
            self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def update(self):
        if not self.validate_inputs():
            return
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            cur.execute(
                "UPDATE student SET name=?,email=?,gender=?,dob=?,contact=?,admission=?,course=?,state=?,city=?,pincode=?,address=? WHERE roll=?",
                (self.var_name.get(), self.var_email.get(), self.var_gender.get(), self.var_dob.get(),
                 self.var_contact.get(), self.var_admission.get(), self.var_course.get(), self.var_state.get(),
                 self.var_city.get(), self.var_pincode.get(), self.txt_address.get("1.0", END), self.var_roll.get()))
            con.commit()
            messagebox.showinfo("Success", "Student updated successfully", parent=self.root)
            self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def delete(self):
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
            con.commit()
            messagebox.showinfo("Success", "Student deleted successfully", parent=self.root)
            self.show()
            self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def show(self):
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM student")
            rows = cur.fetchall()
            self.StudentTable.delete(*self.StudentTable.get_children())
            for row in rows:
                self.StudentTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    # ===== Fixed Search =====
    def search(self):
        con = sqlite3.connect("srms.db")
        cur = con.cursor()
        try:
            roll_search = self.var_search.get().strip()
            if roll_search == "":
                messagebox.showerror("Error", "Please enter a Roll No", parent=self.root)
                return
            cur.execute("SELECT * FROM student WHERE TRIM(roll)=?", (roll_search,))
            row = cur.fetchone()
            self.StudentTable.delete(*self.StudentTable.get_children())
            if row:
                self.StudentTable.insert('', END, values=row)
            else:
                messagebox.showinfo("Info", "No Record Found", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def get_data(self, ev):
        f = self.StudentTable.focus()
        content = self.StudentTable.item(f)
        row = content['values']
        if row:
            self.var_roll.set(row[0])
            self.var_name.set(row[1])
            self.var_email.set(row[2])
            self.var_gender.set(row[3])
            self.var_dob.set(row[4])
            self.var_contact.set(row[5])
            self.var_admission.set(row[6])
            self.var_course.set(row[7])
            self.var_state.set(row[8])
            self.var_city.set(row[9])
            self.var_pincode.set(row[10])
            self.txt_address.delete("1.0", END)
            self.txt_address.insert(END, row[11])

    def clear(self):
        self.var_roll.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_dob.set("")
        self.var_contact.set("")
        self.var_admission.set("")
        self.var_course.set("")
        self.var_state.set("Andhra Pradesh")
        self.var_city.set("")
        self.var_pincode.set("")
        self.txt_address.delete("1.0", END)

if __name__ == "__main__":
    from tkinter import Tk
    root = Tk()
    obj = Student(root)
    root.mainloop()
