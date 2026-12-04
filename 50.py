import sqlite3

# Connect to database
con = sqlite3.connect("student.db")
cur = con.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS Student(
    id INTEGER
name TEXT,
    marks INTEGER
)
""")

# Insert records
cur.execute("DELETE FROM Student")

data = [
    (1, 'Mahek', 99),
    (2, 'Arjun', 90),
    (3, 'Priya', 95),
    (4, 'Krisha', 75)
]

cur.executemany("INSERT INTO Student VALUES (?, ?, ?)", data)
con.commit()
# Fetch one record
cur.execute("SELECT * FROM Student")
print("Fetch One:")
print(cur.fetchone())

# Fetch many records
cur.execute("SELECT * FROM Student")
print("\nFetch Many:")
print(cur.fetchmany(2))

# Fetch all records
cur.execute("SELECT * FROM Student")
print("\nFetch All:")
print(cur.fetchall())

# Close connection
con.close()
