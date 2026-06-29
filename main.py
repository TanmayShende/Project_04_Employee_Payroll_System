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


def add_employee():

    name = input(
        "\nEnter employee name: "
    )

    salary = int(
        input(
            "Enter salary: "
        )
    )

    cursor.execute(
        """
        INSERT INTO employees(
        name,
        salary
        )
        VALUES (?,?)
        """,
        (
            name,
            salary
        )
    )

    connection.commit()

    print(
        "\nEmployee added"
    )


print(
    "\nEMPLOYEE PAYROLL SYSTEM"
)

print(
    "1 - Add Employee"
)

choice = input(
    "\nEnter choice: "
)

if choice == "1":

    add_employee()