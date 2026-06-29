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
    
def view_employees():

    print("\nALL EMPLOYEES\n")

    cursor.execute(
        "SELECT * FROM employees"
    )

    employees = cursor.fetchall()

    print(
        "ID | Name | Salary"
    )

    for row in employees:

        print(
            f"{row[0]} | {row[1]} | ₹{row[2]}"
        )

print(
    "\nEMPLOYEE PAYROLL SYSTEM"
)

print("1 - Add Employee")
print("2 - View Employees")

choice = input(
    "\nEnter choice: "
)

if choice == "1":

    add_employee()

elif choice == "2":

    view_employees()

def view_employees():

    print("\nALL EMPLOYEES\n")

    cursor.execute(
        "SELECT * FROM employees"
    )

    employees = cursor.fetchall()

    print(
        "ID | Name | Salary"
    )

    for row in employees:

        print(
            f"{row[0]} | {row[1]} | ₹{row[2]}"
        )