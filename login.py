#username:admin
#password:admin123

from tkinter import *
from tkinter import messagebox
import sqlite3
import subprocess

class Login:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System")
        self.root.geometry("400x300+500+200")
        self.root.config(bg="white")

        # Title
        Label(self.root, text="Login", font=("times new roman", 20, "bold"), bg="white").pack(pady=20)

        # Username
        Label(self.root, text="Username", font=("times new roman", 15), bg="white").place(x=50, y=80)
        self.txt_user = Entry(self.root, font=("times new roman", 15), bg="lightyellow")
        self.txt_user.place(x=170, y=80, width=180)

        # Password
        Label(self.root, text="Password", font=("times new roman", 15), bg="white").place(x=50, y=130)
        self.txt_pass = Entry(self.root, font=("times new roman", 15), bg="lightyellow", show="*")
        self.txt_pass.place(x=170, y=130, width=180)

        # Login Button
        Button(self.root, text="Login", font=("times new roman", 15, "bold"), bg="#4caf50", fg="white",
               cursor="hand2", command=self.login).place(x=150, y=200, width=100, height=35)

    def login(self):
        username = self.txt_user.get()
        password = self.txt_pass.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return

        con = sqlite3.connect("login.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        row = cur.fetchone()
        con.close()

        if row:
            messagebox.showinfo("Success", f"Welcome {username}", parent=self.root)
            self.root.destroy()   # close login window

            # Launch dashboard.py in new window
            subprocess.Popen(["python", "dashboard.py"])

        else:
            messagebox.showerror("Error", "Invalid Username/Password", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Login(root)
    root.mainloop()
