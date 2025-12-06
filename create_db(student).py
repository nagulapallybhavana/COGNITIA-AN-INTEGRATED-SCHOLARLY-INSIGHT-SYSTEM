import sqlite3

def create_tables():
    con = sqlite3.connect("student.db")
    cur = con.cursor()

    # Student Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS student (
        roll TEXT PRIMARY KEY,
        name TEXT,
        email TEXT,
        gender TEXT,
        dob TEXT,
        contact TEXT,
        admission TEXT,
        state TEXT,
        city TEXT,
        pincode TEXT,
        address TEXT,
        course TEXT
    )
    """)

    con.commit()
    con.close()

    # Courses Database
    con = sqlite3.connect("courses.db")
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS course (
        cid INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        duration TEXT,
        charges TEXT,
        description TEXT
    )
    """)
    con.commit()
    con.close()

    # Login Database
    con = sqlite3.connect("login.db")
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT
    )
    """)
    # Insert default login credentials
    cur.execute("INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)", ("admin", "admin123"))
    cur.execute("INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)", ("user", "user123"))
    con.commit()
    con.close()

if __name__ == "__main__":
    create_tables()
    print("All databases created successfully.")
