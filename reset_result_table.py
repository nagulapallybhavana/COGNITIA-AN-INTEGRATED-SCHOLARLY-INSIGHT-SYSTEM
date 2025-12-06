# import sqlite3

# def reset_result_table():
#     try:
#         con = sqlite3.connect("rms.db")
#         cur = con.cursor()

#         # Drop old result table if exists
#         cur.execute("DROP TABLE IF EXISTS result")

#         # Create result table with correct schema
#         cur.execute("""
#             CREATE TABLE result (
#                 roll TEXT PRIMARY KEY,
#                 name TEXT,
#                 course TEXT,
#                 marks REAL,
#                 total REAL,
#                 percent REAL
#             )
#         """)

#         con.commit()
#         con.close()
#         print("Result table has been reset successfully.")
#     except Exception as e:
#         print(f"Error resetting result table: {e}")

# if __name__ == "__main__":
#     reset_result_table()

import sqlite3

con = sqlite3.connect("srms.db")
cur = con.cursor()

# Check existing columns
cur.execute("PRAGMA table_info(result)")
print(cur.fetchall())

# Drop old result table if schema is wrong
cur.execute("DROP TABLE IF EXISTS result")

# Recreate correct schema
cur.execute("""
CREATE TABLE IF NOT EXISTS result (
    rid INTEGER PRIMARY KEY AUTOINCREMENT,
    roll INTEGER,
    name TEXT,
    course TEXT,
    marks_obtained TEXT,
    full_marks TEXT,
    per TEXT
)
""")

con.commit()
con.close()
print("✅ Result table reset successfully!")
