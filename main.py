import sqlite3


connection = sqlite3.connect(
    "employees.db"
)

cursor = connection.cursor()


cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS employees(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        salary INTEGER
    )
"""
)


connection.commit()

print("\nEMPLOYEE PAYROLL SYSTEM")

print("Database Ready")