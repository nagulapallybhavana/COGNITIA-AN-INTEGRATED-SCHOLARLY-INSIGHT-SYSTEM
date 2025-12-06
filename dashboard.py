# from tkinter import *
# from PIL import Image, ImageTk
# from course import Course          # Make sure course.py exists and has Course class
# from report import ViewResult      # Import only ViewResult since Report is missing
# from student import Student        # Make sure student.py exists and has Student class
# from result import Result          # Make sure result.py exists and has Result class

# class RMS:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("COGNITIA : An Integrated Scholarly Insight System")
#         self.root.geometry("1350x700+0+0")
#         self.root.config(bg="white")

#         # === Logo ===
#         self.logo_dash = Image.open("images/logo.png")
#         self.logo_dash = self.logo_dash.resize((50, 50), Image.Resampling.LANCZOS)
#         self.logo_dash = ImageTk.PhotoImage(self.logo_dash)

#         title = Label(self.root, text="  COGNITIA", image=self.logo_dash,
#                       compound=LEFT, font=("goudy old style", 20, "bold"), bg="#033054", fg="white",
#                       padx=10, anchor="w")
#         title.place(x=0, y=0, relwidth=1, height=50)

#         # === Menu Frame ===
#         M_Frame = LabelFrame(self.root, text="Menus", font=("times new roman", 15, "bold"),
#                              bg="white", bd=2, relief=RIDGE)
#         M_Frame.place(x=10, y=70, width=1340, height=90)

#         button_style = {
#             "font": ("goudy old style", 15, "bold"),
#             "bg": "#033054", "fg": "white",
#             "cursor": "hand2", "bd": 0, "relief": FLAT
#         }

#         Button(M_Frame, text="Course", command=self.open_course_window, width=18, **button_style).place(x=20, y=15)
#         Button(M_Frame, text="Student", command=self.open_student_window, width=18, **button_style).place(x=275, y=15)
#         Button(M_Frame, text="Result", command=self.open_result_window, width=18, **button_style).place(x=530, y=15)
#         Button(M_Frame, text="View Student Results", command=self.open_report_window, width=22, **button_style).place(x=785, y=15)
#         Button(M_Frame, text="Logout", width=18, **button_style).place(x=1085, y=15)

#         # === Background Image ===
#         self.bg_img = Image.open("images/background.jpg")
#         self.bg_img = self.bg_img.resize((750, 350), Image.Resampling.LANCZOS)
#         self.bg_img = ImageTk.PhotoImage(self.bg_img)
#         self.lbl_bg = Label(self.root, image=self.bg_img)
#         self.lbl_bg.place(x=450, y=180, width=750, height=350)

#         # === Info Labels ===
#         self.lbl_total_courses = Label(self.root, text="Total Courses\n[ 0 ]",
#                                        font=("goudy old style", 20, "bold"), bd=5, relief=RIDGE,
#                                        bg="#e1f5fe", fg="#033054")
#         self.lbl_total_courses.place(x=450, y=540, width=350, height=100)

#         self.lbl_total_results = Label(self.root, text="Total Results\n[ 0 ]",
#                                        font=("goudy old style", 20, "bold"), bd=5, relief=RIDGE,
#                                        bg="#ffe0b2", fg="#033054")
#         self.lbl_total_results.place(x=850, y=540, width=350, height=100)

#     def open_course_window(self):
#         self.new_win = Toplevel(self.root)
#         self.new_obj = Course(self.new_win)

#     def open_student_window(self):
#         self.new_win = Toplevel(self.root)
#         self.new_obj = Student(self.new_win)

#     def open_result_window(self):
#         self.new_win = Toplevel(self.root)
#         self.new_obj = Result(self.new_win)

#     def open_report_window(self):
#         self.new_win = Toplevel(self.root)
#         self.new_obj = ViewResult(self.new_win)


# if __name__ == "__main__":
#     root = Tk()
#     obj = RMS(root)
#     root.mainloop()


from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import subprocess
from course import Course
from report import ViewResult
from student import Student
from result import Result

class RMS:
    def __init__(self, root):
        self.root = root
        self.root.title("COGNITIA : An Integrated Scholarly Insight System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        # === Logo ===
        self.logo_dash = Image.open("images/logo.png")
        self.logo_dash = self.logo_dash.resize((50, 50), Image.Resampling.LANCZOS)
        self.logo_dash = ImageTk.PhotoImage(self.logo_dash)

        title = Label(self.root, text="  COGNITIA", image=self.logo_dash,
                      compound=LEFT, font=("goudy old style", 20, "bold"), bg="#033054", fg="white",
                      padx=10, anchor="w")
        title.place(x=0, y=0, relwidth=1, height=50)

        # === Menu Frame ===
        M_Frame = LabelFrame(self.root, text="Menus", font=("times new roman", 15, "bold"),
                             bg="white", bd=2, relief=RIDGE)
        M_Frame.place(x=10, y=70, width=1340, height=90)

        button_style = {
            "font": ("goudy old style", 15, "bold"),
            "bg": "#033054", "fg": "white",
            "cursor": "hand2", "bd": 0, "relief": FLAT
        }

        Button(M_Frame, text="Course", command=self.open_course_window, width=18, **button_style).place(x=20, y=15)
        Button(M_Frame, text="Student", command=self.open_student_window, width=18, **button_style).place(x=275, y=15)
        Button(M_Frame, text="Result", command=self.open_result_window, width=18, **button_style).place(x=530, y=15)
        Button(M_Frame, text="View Student Results", command=self.open_report_window, width=22, **button_style).place(x=785, y=15)
        Button(M_Frame, text="Logout", command=self.logout, width=18, **button_style).place(x=1085, y=15)

        # === Background Image ===
        self.bg_img = Image.open("images/background.jpg")
        self.bg_img = self.bg_img.resize((750, 350), Image.Resampling.LANCZOS)
        self.bg_img = ImageTk.PhotoImage(self.bg_img)
        self.lbl_bg = Label(self.root, image=self.bg_img)
        self.lbl_bg.place(x=450, y=180, width=750, height=350)

        # === Info Labels ===
        self.lbl_total_courses = Label(self.root, text="Total Courses\n[ 0 ]",
                                       font=("goudy old style", 20, "bold"), bd=5, relief=RIDGE,
                                       bg="#e1f5fe", fg="#033054")
        self.lbl_total_courses.place(x=450, y=540, width=350, height=100)

        self.lbl_total_results = Label(self.root, text="Total Results\n[ 0 ]",
                                       font=("goudy old style", 20, "bold"), bd=5, relief=RIDGE,
                                       bg="#ffe0b2", fg="#033054")
        self.lbl_total_results.place(x=850, y=540, width=350, height=100)

    # --- Menu Functions ---
    def open_course_window(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = Course(self.new_win)

    def open_student_window(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = Student(self.new_win)

    def open_result_window(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = Result(self.new_win)

    def open_report_window(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = ViewResult(self.new_win)

    # --- Logout Function ---
    def logout(self):
        confirm = messagebox.askyesno("Logout", "Are you sure you want to logout?", parent=self.root)
        if confirm:
            self.root.destroy()
            subprocess.Popen(["python", "login.py"])  # reopen login window


if __name__ == "__main__":
    root = Tk()
    obj = RMS(root)
    root.mainloop()
