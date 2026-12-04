import sqlite3

# Connect to database
con = sqlite3.connect("student.db")
cur = con.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS Student(
    id INTEGER,
    name TEXT,
    marks INTEGER
)
""")
# Insert record
cur.execute(
    "INSERT INTO Student VALUES (?, ?, ?)",
    (1, 'Mahek', 90)
)

# Execute SELECT query
cur.execute("SELECT * FROM Student")

# Display records
records = cur.fetchall()

for row in records:
    print(row)
# Save changes
con.commit()

# Close connection
con.close()
