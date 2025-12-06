import sqlite3

def create_login_db():
    con = sqlite3.connect("login.db")
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)
    # Insert some default users
    cur.execute("INSERT OR IGNORE INTO users (username, password) VALUES (?,?)", ("admin", "admin123"))
    cur.execute("INSERT OR IGNORE INTO users (username, password) VALUES (?,?)", ("user", "user123"))
    con.commit()
    con.close()
    print("Login database created with default users.")

if __name__ == "__main__":
    create_login_db()
