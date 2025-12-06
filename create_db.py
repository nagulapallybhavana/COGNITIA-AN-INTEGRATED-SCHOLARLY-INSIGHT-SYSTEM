# import sqlite3

# def create_database():
#     con = sqlite3.connect("rms.db")
#     cur = con.cursor()

#     # === Course Table ===
#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS course (
#             cid INTEGER PRIMARY KEY AUTOINCREMENT,
#             name TEXT NOT NULL,
#             duration TEXT,
#             charges TEXT,
#             description TEXT
#         )
#     """)

#     # === Student Table ===
#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS student (
#             roll TEXT PRIMARY KEY,
#             name TEXT NOT NULL,
#             email TEXT,
#             gender TEXT,
#             dob TEXT,
#             contact TEXT,
#             admission TEXT,
#             course TEXT,
#             state TEXT,
#             city TEXT,
#             pin TEXT,
#             address TEXT
#         )
#     """)

#     # === Result Table ===
#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS result (
#             rid INTEGER PRIMARY KEY AUTOINCREMENT,
#             roll TEXT NOT NULL,
#             name TEXT NOT NULL,
#             course TEXT NOT NULL,
#             marks_obtained TEXT NOT NULL,
#             full_marks TEXT NOT NULL,
#             percentage TEXT NOT NULL,
#             FOREIGN KEY (roll) REFERENCES student(roll)
#         )
#     """)

#     con.commit()
#     con.close()
#     print("Database and tables created successfully!")

# if __name__ == "__main__":
#     create_database()






import sqlite3

def create_db():
    con = sqlite3.connect(database="srms.db")
    cur = con.cursor()

    # ----------------- Course Table ----------------- #
    cur.execute("""
    CREATE TABLE IF NOT EXISTS course (
        cid INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        duration TEXT,
        charges TEXT,
        description TEXT
    )
    """)

    # Insert default courses if not exist
    default_courses = [("Python", "3 Months", "5000", "Python programming"),
                       ("Java", "3 Months", "6000", "Java programming"),
                       ("C++", "3 Months", "4000", "C++ programming")]
    for course in default_courses:
        cur.execute("INSERT OR IGNORE INTO course (name, duration, charges, description) VALUES (?, ?, ?, ?)", course)

    # ----------------- Student Table ----------------- #
    cur.execute("""
    CREATE TABLE IF NOT EXISTS student (
        roll TEXT PRIMARY KEY,
        name TEXT,
        email TEXT,
        gender TEXT,
        dob TEXT,
        contact TEXT,
        admission TEXT,
        course TEXT,
        state TEXT,
        city TEXT,
        pincode TEXT,
        address TEXT
    )
    """)

    # ----------------- Result Table ----------------- #
    cur.execute("""
    CREATE TABLE IF NOT EXISTS result (
        rid INTEGER PRIMARY KEY AUTOINCREMENT,
        roll TEXT,
        name TEXT,
        course TEXT,
        marks_obtained TEXT,
        full_marks TEXT,
        per TEXT,
        FOREIGN KEY (roll) REFERENCES student (roll)
    )
    """)

    # ----------------- Login Table ----------------- #
    cur.execute("""
    CREATE TABLE IF NOT EXISTS login (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # Insert default login credentials if not exist
    cur.execute("SELECT * FROM login WHERE username=?", ("admin",))
    if not cur.fetchone():
        cur.execute("INSERT INTO login (username, password) VALUES (?, ?)", ("admin", "admin123"))

    con.commit()
    con.close()
    print("Database created/fixed successfully!")

if __name__ == "__main__":
    create_db()
