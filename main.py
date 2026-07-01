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

# Get validated salary input
def get_salary():

    while True:

        try:

            salary = int(
                input(
                    "Enter salary: "
                )
            )

            if salary < 0:

                print(
                    "\nSalary cannot be negative"
                )

                continue

            return salary

        except ValueError:

            print(
                "\nEnter numbers only"
            )

# Add new employee
def add_employee():

    name = input(
        "\nEnter employee name: "
    ).strip()

    salary = get_salary()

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

# View all employees
def view_employees():

    print("\nALL EMPLOYEES\n")

    cursor.execute(
        "SELECT * FROM employees"
    )

    employees = cursor.fetchall()

    if len(employees) == 0:

        print("No employees found")

        return

    print(
        "ID | Name | Salary"
    )

    for row in employees:

        print(
            f"{row[0]} | {row[1].strip()} | ₹{row[2]}"
        )
        
# Display payroll summary
def payroll_summary():

  

    print("\nPAYROLL SUMMARY\n")

    cursor.execute(
        "SELECT salary FROM employees"
    )

    rows = cursor.fetchall()

    if len(rows) == 0:

        print(
            "No employees found"
        )

        return

    total = 0

    for row in rows:

        total += row[0]

    average = total / len(rows)

    print(
        f"Total Employees: {len(rows)}"
    )

    print(
        f"Total Salary: ₹{total}"
    )

    print(
        f"Average Salary: ₹{average:.2f}"
    )

# Search employee by name
def search_employee():

    employee = input(
        "\nEnter employee name: "
    ).strip()

    cursor.execute(
        """
        SELECT *
        FROM employees
        WHERE TRIM(LOWER(name)) = TRIM(LOWER(?))
        """,
        (
            employee,
        )
    )

    result = cursor.fetchone()

    if result:

        print(
            f"\n{result[1].strip()} | ₹{result[2]}"
        )

    else:

        print(
            "\nEmployee not found"
        )

# Delete employee by name
def delete_employee():

    employee = input(
        "\nEnter employee name: "
    ).strip()

    cursor.execute(
        """
        DELETE FROM employees
        WHERE TRIM(LOWER(name)) = TRIM(LOWER(?))
        """,
        (
            employee,
        )
    )

    connection.commit()

    if cursor.rowcount > 0:

        print(
            "\nEmployee deleted"
        )

    else:

        print(
            "\nEmployee not found"
        )

# Display highest paid employee
def highest_paid_employee():

    print("\nHIGHEST PAID EMPLOYEE\n")

    cursor.execute(
        """
        SELECT name, salary
        FROM employees
        ORDER BY salary DESC
        LIMIT 1
        """
    )

    employee = cursor.fetchone()

    if employee:

        print(
            f"Name: {employee[0].strip()}"
        )

        print(
            f"Salary: ₹{employee[1]}"
        )

    else:

        print(
            "No employees found"
        )

# Main application menu
def main():

    while True:

        print("\nEMPLOYEE PAYROLL SYSTEM")

        print("1 - Add Employee")
        print("2 - View Employees")
        print("3 - Payroll Summary")
        print("4 - Search Employee")
        print("5 - Delete Employee")
        print("6 - Highest Paid Employee")
        print("7 - Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":

            add_employee()

        elif choice == "2":

            view_employees()

        elif choice == "3":

            payroll_summary()

        elif choice == "4":

            search_employee()

        elif choice == "5":

            delete_employee()

        elif choice == "6":

            highest_paid_employee()

        elif choice == "7":

            print("\nGoodbye")

            break

        else:

            print("\nInvalid choice")


main()
connection.close()